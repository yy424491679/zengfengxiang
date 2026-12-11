"""把符合条件的记录连同表头写到指定 CSV。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike
from collections.abc import Callable

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格
from zfx.文件._原子文本 import 原子文本写入

路径 = str | PathLike[str]


def 筛选行到文件(
    文件路径: 路径, 输出路径: 路径, 条件: Callable[[dict[str, str]], bool], *,
    编码: str = "utf-8-sig", 分隔符: str = ",",
) -> int:
    """把符合条件的记录连同表头写到指定 CSV。

    功能说明:
        每条记录以字典传给条件函数；返回真时保留原行。逐条处理并在成功后替换输出文件。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        输出路径 (str | PathLike[str]): 完整输出文件路径。目标存在时，成功后替换原文件。
        条件 (Callable): 接收一条记录字典，返回真表示保留原行。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Returns:
        int: 写出的数据记录数，没有命中时只写原表头。

    Raises:
        ValueError: 参数设置无效，或表头、列数与 CSV 语法不符合要求。
        OSError: 文件或目录无法访问。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    if not callable(条件):
        raise TypeError("条件应是接收一行字典的函数")
    with 表._写锁, 原子文本写入(输出路径, 编码, 换行="") as 输出:
        with 表.打开表() as (列名, 记录):
            命中 = (行 for 行 in 记录 if 条件(dict(zip(列名, 行))))
            return 表.写到流(输出, 列名 or None, 命中)


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        仅标题 = 根 / "仅标题.csv"
        仅标题.write_text("编号,昵称\n", encoding="utf-8")
        列数错误 = 根 / "列数错误.csv"
        列数错误.write_text("编号,昵称\n001\n", encoding="utf-8")
        目标 = 根 / "输出.csv"

        print("示例1：匹配昵称")
        print(筛选行到文件(账号, 目标, lambda 行: 行['昵称'] == '小林'))

        print("示例2：全部保留")
        print(筛选行到文件(账号, 目标, lambda 行: True))

        print("示例3：没有匹配记录")
        print(筛选行到文件(账号, 目标, lambda 行: False))

        print("示例4：只有表头")
        print(筛选行到文件(仅标题, 目标, lambda 行: True))

        print("示例5：输入列数异常")
        try:
            print(筛选行到文件(列数错误, 目标, lambda 行: True))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：导出一批待联系的会员")
        待联系 = {'001','003'}
        print('联系名单', 筛选行到文件(账号, 目标, lambda 行: 行['编号'] in 待联系), '人')
