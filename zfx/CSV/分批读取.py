"""每次从 CSV 读取一批记录。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike
from collections.abc import Iterator
from typing import TYPE_CHECKING, Literal, overload
from contextlib import closing
from itertools import islice

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格

路径 = str | PathLike[str]


if TYPE_CHECKING:
    @overload
    def 分批读取(
        文件路径: 路径, 每批行数: int = 1000, *,
        有表头: Literal[True] = True, 编码: str = "utf-8-sig", 分隔符: str = ",",
    ) -> Iterator[list[dict[str, str]]]: ...

    @overload
    def 分批读取(
        文件路径: 路径, 每批行数: int = 1000, *,
        有表头: Literal[False], 编码: str = "utf-8-sig", 分隔符: str = ",",
    ) -> Iterator[list[list[str]]]: ...

    @overload
    def 分批读取(
        文件路径: 路径, 每批行数: int = 1000, *,
        有表头: bool, 编码: str = "utf-8-sig", 分隔符: str = ",",
    ) -> Iterator[list[dict[str, str]] | list[list[str]]]: ...


def 分批读取(
    文件路径: 路径, 每批行数: int = 1000, *,
    有表头: bool = True, 编码: str = "utf-8-sig", 分隔符: str = ",",
) -> Iterator[list[dict[str, str]] | list[list[str]]]:
    """每次从 CSV 读取一批记录。

    功能说明:
        按完整记录计数，最后一批可以较短。提前退出可用 contextlib.closing 及时关闭迭代器。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        每批行数 (int): 每一批最多包含的数据记录数，默认 1000。
        有表头 (bool): 默认 True，将首条记录作为列名；False 表示首条也是数据。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Yields:
        list[dict[str, str] | list[str]]: 依次产出非空列表，批内记录的顺序与文件一致。

    Raises:
        ValueError: 参数设置无效，或表头、列数与 CSV 语法不符合要求。
        OSError: 文件无法读取。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    表.正整数(每批行数, "每批行数")
    with closing(表.读行(有表头)) as 行流:
        while 批次 := list(islice(行流, 每批行数)):
            yield 批次


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        含逗号 = 根 / "含逗号.csv"
        含逗号.write_text("编号,昵称\n001,\"林,小明\"\n", encoding="utf-8")
        空表 = 根 / "空表.csv"
        空表.write_text("", encoding="utf-8")

        print("示例1：每两条为一批")
        print(list(分批读取(账号, 2)))

        print("示例2：每条单独成批")
        print(list(分批读取(账号, 1)))

        print("示例3：批大小超过实际数量")
        print(list(分批读取(含逗号, 50)))

        print("示例4：空表没有批次")
        print(list(分批读取(空表, 3)))

        print("示例5：批大小不能为零")
        try:
            print(list(分批读取(账号, 0)))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：按批次统计需要复核的账号")
        for 批号, 一批 in enumerate(分批读取(账号, 2), 1):
            print('批次', 批号, '需复核', [行['编号'] for 行 in 一批 if 行['昵称'] == '小林'])
