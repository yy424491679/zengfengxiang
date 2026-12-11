"""统计 CSV 中完整数据记录的条数。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格

路径 = str | PathLike[str]


def 统计数据行数(
    文件路径: 路径, *,
    有表头: bool = True, 编码: str = "utf-8-sig", 分隔符: str = ",",
) -> int:
    """统计 CSV 中完整数据记录的条数。

    功能说明:
        跳过空白物理行；引号包住的多行内容只算一条记录。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        有表头 (bool): 默认 True，将首条记录作为列名；False 表示首条也是数据。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Returns:
        int: 数据记录数，默认不含表头。

    Raises:
        ValueError: 参数设置无效，或表头、列数与 CSV 语法不符合要求。
        OSError: 文件或目录无法访问。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    with 表.打开表(有表头) as (_, 记录):
        return sum(1 for _ in 记录)


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        无表头 = 根 / "无表头.csv"
        无表头.write_text("001,小林\n002,小周\n", encoding="utf-8")
        含逗号 = 根 / "含逗号.csv"
        含逗号.write_text("编号,昵称\n001,\"林,小明\"\n", encoding="utf-8")
        多行字段 = 根 / "多行字段.csv"
        多行字段.write_text("编号,备注\n001,\"第一行\n第二行\"\n", encoding="utf-8")
        列数错误 = 根 / "列数错误.csv"
        列数错误.write_text("编号,昵称\n001\n", encoding="utf-8")
        空表 = 根 / "空表.csv"
        空表.write_text("", encoding="utf-8")

        print("示例1：统计账号")
        print(统计数据行数(账号))

        print("示例2：无表头也统计第一行")
        print(统计数据行数(无表头, 有表头=False))

        print("示例3：跨行备注只算一条")
        print(统计数据行数(多行字段))

        print("示例4：空文件")
        print(统计数据行数(空表))

        print("示例5：列数不符")
        try:
            print(统计数据行数(列数错误))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：计算多份日报的记录总量")
        每日条数 = [统计数据行数(路径名) for 路径名 in [账号, 含逗号]]
        print('合计', sum(每日条数), '条')
