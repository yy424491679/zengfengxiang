"""按记录逐条读取 CSV，适合大文件。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike
from collections.abc import Iterator
from typing import TYPE_CHECKING, Literal, overload

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格

路径 = str | PathLike[str]


if TYPE_CHECKING:
    @overload
    def 逐行读取(
        文件路径: 路径, *,
        有表头: Literal[True] = True, 编码: str = "utf-8-sig", 分隔符: str = ",",
    ) -> Iterator[dict[str, str]]: ...

    @overload
    def 逐行读取(
        文件路径: 路径, *,
        有表头: Literal[False], 编码: str = "utf-8-sig", 分隔符: str = ",",
    ) -> Iterator[list[str]]: ...

    @overload
    def 逐行读取(
        文件路径: 路径, *,
        有表头: bool, 编码: str = "utf-8-sig", 分隔符: str = ",",
    ) -> Iterator[dict[str, str] | list[str]]: ...


def 逐行读取(
    文件路径: 路径, *,
    有表头: bool = True, 编码: str = "utf-8-sig", 分隔符: str = ",",
) -> Iterator[dict[str, str] | list[str]]:
    """按记录逐条读取 CSV，适合大文件。

    功能说明:
        有表头时每条是字典，无表头时每条是列表。提前结束可用 contextlib.closing 及时关闭文件。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        有表头 (bool): 默认 True，将首条记录作为列名；False 表示首条也是数据。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Yields:
        dict[str, str] | list[str]: 每次得到一条完整数据记录。读取错误在迭代到相应位置时报告。

    Raises:
        ValueError: 参数设置无效，或表头、列数与 CSV 语法不符合要求。
        OSError: 文件无法读取。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    yield from 表.读行(有表头)


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        无表头 = 根 / "无表头.csv"
        无表头.write_text("001,小林\n002,小周\n", encoding="utf-8")
        多行字段 = 根 / "多行字段.csv"
        多行字段.write_text("编号,备注\n001,\"第一行\n第二行\"\n", encoding="utf-8")
        列数错误 = 根 / "列数错误.csv"
        列数错误.write_text("编号,昵称\n001\n", encoding="utf-8")
        空表 = 根 / "空表.csv"
        空表.write_text("", encoding="utf-8")
        目标 = 根 / "输出.csv"

        print("示例1：按行查看")
        for 行 in 逐行读取(账号):
            print(行)

        print("示例2：无表头时取得列表")
        print(list(逐行读取(无表头, 有表头=False)))

        print("示例3：多行内容保持在一起")
        print(list(逐行读取(多行字段)))

        print("示例4：空输入")
        print(list(逐行读取(空表)))

        print("示例5：读取过程中报告错误")
        try:
            print(list(逐行读取(列数错误)))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：找到目标账号就关闭文件")
        from contextlib import closing
        with closing(逐行读取(账号)) as 数据:
            命中 = next((行 for 行 in 数据 if 行['编号'] == '002'), None)
        print(命中)
