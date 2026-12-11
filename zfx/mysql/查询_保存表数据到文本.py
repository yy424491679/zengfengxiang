from __future__ import annotations
import json
import os
import re
from collections.abc import Mapping
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import List, Optional, Sequence, Union


PathLike = Union[str, Path]


def 查询_保存表数据到文本(
    连接对象,
    表名: str,
    字段列表: Optional[Union[Sequence[str], PathLike]] = None,
    保存路径: Optional[PathLike] = None,
    *,
    编码: str = "utf-8",
) -> bool:
    """查询指定 MySQL 表的数据，并按 JSON Lines 格式保存到本地文本文件。

    功能说明:
        查询指定 MySQL 表的数据，并按 JSON Lines 格式保存到本地文本文件。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 数据库连接对象。
        表名 (str): 要查询的表名（仅允许字母、数字、下划线）。
        字段列表 (Optional[Union[Sequence[str], PathLike]]): - 传入字段名序列时，仅导出这些字段，例如 ["slug", "os", "drm"]；
            - 传入 None 时，导出整张表；
            - 也支持省略字段列表，将本参数直接作为 保存路径 使用。
        保存路径 (Optional[PathLike]): 文本文件保存路径。
        编码 (str): 写入文件使用的编码，默认 utf-8。

    Returns:
        bool:
            - True  : 查询并保存成功（即使结果为空，也会创建空文件）。
            - False : 参数非法、查询失败或写入失败。

    Notes:
        - 可指定字段列表，仅导出这些字段；
        - 不传字段列表时，默认导出整张表的所有字段；
        - 保存格式为 JSON Lines：一行一条记录，每行是一个 JSON 对象；
        - 字符串中的逗号、制表符、换行等会被 JSON 自动转义，避免分隔符混淆；
        - 查询失败、参数非法或写入失败时返回 False；
        - 不打印、不抛异常。


        同时支持返回元组和字典的游标。每次最多取出 1000 行，完整写入后替换目标。
        PyMySQL 的默认游标仍会在客户端缓冲查询结果。导出大表时，可在建立连接时
        指定 SSCursor 或 SSDictCursor，让驱动按需从服务器读取。

    Examples:
        查询_保存表数据到文本(连接对象, "game", ["slug", "os", "drm"], r"C:\\数据.txt")
        查询_保存表数据到文本(连接对象, "game", r"C:\\数据.txt")
    """
    临时路径 = None
    try:
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return False

        if 保存路径 is None:
            if isinstance(字段列表, (str, Path)):
                保存路径 = 字段列表
                字段列表 = None
            else:
                return False

        输出路径 = Path(保存路径)
        if not str(输出路径).strip():
            return False

        查询字段列表: Optional[List[str]] = None
        if 字段列表 is not None:
            if isinstance(字段列表, (str, Path)):
                return False

            查询字段列表 = list(字段列表)
            if not 查询字段列表:
                return False

            for 字段名 in 查询字段列表:
                if not isinstance(字段名, str) or not re.fullmatch(r"[A-Za-z0-9_]+", 字段名):
                    return False

        if 查询字段列表 is None:
            sql = f"SELECT * FROM `{表名}`"
        else:
            字段表达式 = ", ".join(f"`{字段名}`" for 字段名 in 查询字段列表)
            sql = f"SELECT {字段表达式} FROM `{表名}`"

        with 连接对象.cursor() as 游标:
            游标.execute(sql)
            字段名列表 = [列信息[0] for 列信息 in (游标.description or [])]
            输出路径.parent.mkdir(parents=True, exist_ok=True)
            with NamedTemporaryFile(
                mode="w", dir=输出路径.parent, encoding=编码, newline="\n", delete=False
            ) as 临时文件:
                临时路径 = 临时文件.name
                while True:
                    批次 = 游标.fetchmany(1000)
                    if not 批次:
                        break
                    for 行 in 批次:
                        if isinstance(行, Mapping):
                            记录 = {字段名: 行[字段名] for 字段名 in 字段名列表}
                        else:
                            记录 = dict(zip(字段名列表, 行))
                        临时文件.write(json.dumps(记录, ensure_ascii=False, default=str) + "\n")
        os.replace(临时路径, 输出路径)
        return True
    except Exception:
        return False
    finally:
        if 临时路径 is not None:
            try:
                os.unlink(临时路径)
            except OSError:
                pass


if __name__ == "__main__":
    from unittest.mock import MagicMock

    # 记录发出的 SQL，并模拟返回值。所有示例均在本机运行。
    连接 = MagicMock()
    游标 = 连接.cursor.return_value.__enter__.return_value
    from pathlib import Path
    from tempfile import TemporaryDirectory

    游标.description = [("title",)]

    # 示例1：按默认字段导出
    with TemporaryDirectory() as 目录:
        目标 = Path(目录) / "书目.jsonl"
        游标.fetchmany.side_effect = [[("春日",)], []]
        print(查询_保存表数据到文本(连接, "books", 目标))

    # 示例2：选择要保存的字段
    with TemporaryDirectory() as 目录:
        目标 = Path(目录) / "书目.jsonl"
        游标.fetchmany.side_effect = [[("夏夜",)], []]
        print(查询_保存表数据到文本(连接, "books", ["title"], 目标))

    # 示例3：空表生成空文件
    with TemporaryDirectory() as 目录:
        目标 = Path(目录) / "书目.jsonl"
        游标.fetchmany.side_effect = [[]]
        查询_保存表数据到文本(连接, "books", 目标)
        print(目标.stat().st_size)

    # 示例4：拒绝非法字段
    with TemporaryDirectory() as 目录:
        目标 = Path(目录) / "书目.jsonl"
        print(查询_保存表数据到文本(连接, "books", ["bad field"], 目标))

    # 示例5：断线保留旧文件
    with TemporaryDirectory() as 目录:
        目标 = Path(目录) / "书目.jsonl"
        目标.write_text("旧书目", encoding="utf-8")
        游标.fetchmany.side_effect = OSError()
        print(查询_保存表数据到文本(连接, "books", 目标), 目标.read_text(encoding="utf-8"))

    # 示例6：导出后重读图书名称
    with TemporaryDirectory() as 目录:
        目标 = Path(目录) / "书目.jsonl"
        import json
        游标.fetchmany.side_effect = [[{"title": "春日"}, {"title": "夏夜"}], []]
        if 查询_保存表数据到文本(连接, "books", 目标):
            print([json.loads(行)["title"] for 行 in 目标.read_text(encoding="utf-8").splitlines()])
