"""将 CSV 拆成多份小文件，每一份保留原表头。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike
from itertools import chain, islice
import os

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格

路径 = str | PathLike[str]


def 按行数拆分文件(
    文件路径: 路径, 输出目录: 路径, 每份行数: int, *,
    有表头: bool = True, 编码: str = "utf-8-sig", 分隔符: str = ",",
) -> list[Path]:
    """将 CSV 拆成多份小文件，每一份保留原表头。

    功能说明:
        输出到尚不存在的目录，成功后才发布分片。引号中的跨行文字保持完整；没有数据时生成空目录。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        输出目录 (str | PathLike[str]): 用来存放分片的新目录，父目录须存在，已有目录将报告错误。
        每份行数 (int): 每份分片包含的最大数据记录数，必须为正整数。
        有表头 (bool): 默认 True，将首条记录作为列名；False 表示首条也是数据。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Returns:
        list[Path]: 按顺序返回各分片路径，第一份的文件名为 000001.csv。

    Raises:
        ValueError: 参数设置无效，或表头、列数与 CSV 语法不符合要求。
        OSError: 文件或目录无法访问。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    表.正整数(每份行数, "每份行数")
    目录 = Path(输出目录)
    if os.path.lexists(目录):
        raise FileExistsError(f"输出目录已存在：{目录}")
    清单 = []
    with TemporaryDirectory(prefix=".zfx-csv-", dir=目录.parent) as 暂存:
        分片 = Path(暂存) / "分片"
        分片.mkdir()
        with 表.打开表(有表头) as (列名, 记录):
            for 首条 in 记录:
                名称 = f"{len(清单) + 1:06d}.csv"
                with (分片 / 名称).open("x", encoding=编码, newline="") as 输出:
                    表.写到流(输出, 列名 or None, chain([首条], islice(记录, 每份行数 - 1)))
                清单.append(目录 / 名称)
        if os.name == "nt":
            分片.rename(目录)
        else:
            目录.mkdir()
            try:
                分片.rename(目录)
            except BaseException:
                目录.rmdir()
                raise
    return 清单


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        仅标题 = 根 / "仅标题.csv"
        仅标题.write_text("编号,昵称\n", encoding="utf-8")
        多行字段 = 根 / "多行字段.csv"
        多行字段.write_text("编号,备注\n001,\"第一行\n第二行\"\n", encoding="utf-8")

        print("示例1：每两条分一份")
        print(按行数拆分文件(账号, 根 / '每两条', 2))

        print("示例2：每份最多一条")
        print(按行数拆分文件(账号, 根 / '每条', 1))

        print("示例3：跨行记录保持完整")
        print(按行数拆分文件(多行字段, 根 / '长备注', 1))

        print("示例4：无数据时建立空目录")
        print(按行数拆分文件(仅标题, 根 / '空片', 5))

        print("示例5：避免覆盖已有分片")
        try:
            print(按行数拆分文件(账号, 根, 2))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：为分发生成分组清单")
        分组 = 按行数拆分文件(账号, 根 / '分发', 2)
        for 文件 in 分组:
            print(文件.name, '字节', 文件.stat().st_size)
