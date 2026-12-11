"""按 CSV 表头将所有记录读成字典列表。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格

路径 = str | PathLike[str]


def 读取为字典列表(
    文件路径: 路径, *,
    编码: str = "utf-8-sig", 分隔符: str = ",",
) -> list[dict[str, str]]:
    """按 CSV 表头将所有记录读成字典列表。

    功能说明:
        第一条有效记录用作列名。重复表头、空列名和数据列数不符都会报告位置。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Returns:
        list[dict[str, str]]: 每个字典对应一条记录，值保持文本。

    Raises:
        ValueError: 参数设置无效，或表头、列数与 CSV 语法不符合要求。
        OSError: 文件无法读取。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    return list(表.读行(True))


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        含逗号 = 根 / "含逗号.csv"
        含逗号.write_text("编号,昵称\n001,\"林,小明\"\n", encoding="utf-8")
        多行字段 = 根 / "多行字段.csv"
        多行字段.write_text("编号,备注\n001,\"第一行\n第二行\"\n", encoding="utf-8")
        重复表头 = 根 / "重复表头.csv"
        重复表头.write_text("编号,编号\n1,2\n", encoding="utf-8")
        空表 = 根 / "空表.csv"
        空表.write_text("", encoding="utf-8")

        print("示例1：按列名读取")
        print(读取为字典列表(账号))

        print("示例2：保留带逗号的昵称")
        print(读取为字典列表(含逗号)[0]['昵称'])

        print("示例3：一条含换行的备注")
        print(读取为字典列表(多行字段)[0])

        print("示例4：空表")
        print(读取为字典列表(空表))

        print("示例5：拒绝重复表头")
        try:
            print(读取为字典列表(重复表头))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：将编号与昵称建成查询表")
        查询表 = {行['编号']: 行['昵称'] for 行 in 读取为字典列表(账号)}
        print(查询表.get('001'))
