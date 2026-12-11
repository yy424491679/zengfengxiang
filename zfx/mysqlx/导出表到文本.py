import json
from collections.abc import Mapping, Sequence
from pathlib import Path
from pymysql.connections import Connection
from pymysql.cursors import SSCursor

if not __package__:
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.mysqlx"

from ..文件._原子文本 import 原子文本写入
from .._mysql写入 import _写入会话


def 导出表到文本(连接: Connection, 表名: str, 保存路径: str | Path, *,
           字段: Sequence[str] | None = None, 编码: str = "utf-8", 每批条数: int = 1000) -> int:
    """将指定表逐批写成 JSON Lines 文件，一行对应一条记录；返回导出的记录数。

    功能说明:
        将指定表逐批写成 JSON Lines 文件，一行对应一条记录；返回导出的记录数。

    Args:
        连接 (Connection): 执行本次数据库操作的 PyMySQL 连接。
        表名 (str): 要操作的数据表名称，传名称本身。
        保存路径 (str | Path): 保存结果的完整文件路径，包含文件名。
        字段 (Sequence[str] | None): 需要导出的列名序列；省略时导出全部列。
        编码 (str): 读写文件使用的字符编码。
        每批条数 (int): 每次交给数据库处理或从游标读取的最大行数，须为正整数。

    Returns:
        int: 成功写入 JSON Lines 文件的数据行数。

    Notes:
        字段省略时导出全部字段。每批条数是每次从流式游标取出的上限。
        文件在目标目录内临时写入，成功后替换原文件；空表生成空文件。父目录需要已存在。
        日期、小数等不能直接表示为 JSON 的值会转成字符串，此导出适合阅读和报表。
        文件或数据库错误直接抛出。请使用专用连接，导出过程中避免在同一连接执行其他 SQL。
    """
    表 = _写入会话.安全名称(表名)
    if type(每批条数) is not int or 每批条数 < 1:
        raise ValueError("每批条数必须是正整数")
    if 字段 is None:
        列 = "*"
    else:
        if not isinstance(字段, Sequence) or isinstance(字段, (str, bytes)) or not 字段:
            raise ValueError("字段应为非空的字段名序列")
        if len(set(字段)) != len(字段):
            raise ValueError("导出字段不能重复")
        列 = ", ".join(_写入会话.安全名称(名) for 名 in 字段)
    数量 = 0
    with 原子文本写入(保存路径, 编码, 换行="\n") as 文件:
        with 连接.cursor(SSCursor) as 游标:
            游标.execute(f"SELECT {列} FROM {表}")
            列名 = [说明[0] for 说明 in 游标.description]
            while 批次 := 游标.fetchmany(每批条数):
                for 行 in 批次:
                    记录 = {名: 行[名] for 名 in 列名} if isinstance(行, Mapping) else dict(zip(列名, 行))
                    文件.write(json.dumps(记录, ensure_ascii=False, default=str) + "\n")
                    数量 += 1
    return 数量


if __name__ == "__main__":
    from unittest.mock import MagicMock

    连接 = MagicMock(client_flag=0)
    游标 = 连接.cursor.return_value.__enter__.return_value
    from tempfile import TemporaryDirectory
    游标.description = [('title',)]

    # 示例1：整个表按 JSON 行写入
    with TemporaryDirectory() as 目录:
        游标.fetchmany.side_effect = [[('春日',)], []]
        print(导出表到文本(连接, 'books', Path(目录) / '书目.jsonl'))

    # 示例2：只导出指定字段
    with TemporaryDirectory() as 目录:
        游标.fetchmany.side_effect = [[('秋夜',)], []]
        print(导出表到文本(连接, 'books', Path(目录) / '书目.jsonl', 字段=['title']))

    # 示例3：空表也生成空文件
    with TemporaryDirectory() as 目录:
        路径 = Path(目录) / '空表.jsonl'
        游标.fetchmany.side_effect = [[]]
        print(导出表到文本(连接, 'books', 路径), 路径.stat().st_size)

    # 示例4：拒绝空字段列表
    try:
        导出表到文本(连接, 'books', '导出.jsonl', 字段=[])
    except ValueError as 错误:
        print(错误)

    # 示例5：服务器断线保留旧文件
    with TemporaryDirectory() as 目录:
        路径 = Path(目录) / '上次.jsonl'
        路径.write_text('上次成功的导出', encoding='utf-8')
        游标.fetchmany.side_effect = OSError('模拟断线')
        try:
            导出表到文本(连接, 'books', 路径)
        except OSError as 错误:
            print(错误, 路径.read_text(encoding='utf-8'))

    # 示例6：导出两个批次的书名并重新读取
    with TemporaryDirectory() as 目录:
        路径 = Path(目录) / '书目.jsonl'
        游标.fetchmany.side_effect = [[('春日',)], [('夏夜',)], []]
        数量 = 导出表到文本(连接, 'books', 路径, 每批条数=1)
        书名 = [json.loads(行)['title'] for 行 in 路径.read_text(encoding='utf-8').splitlines()]
        print(数量, 书名)
