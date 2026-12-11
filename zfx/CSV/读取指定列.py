"""按列名或从零开始的序号提取整列文本。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格

路径 = str | PathLike[str]


def 读取指定列(
    文件路径: 路径, 列: str | int, *,
    有表头: bool = True, 编码: str = "utf-8-sig", 分隔符: str = ",",
) -> list[str]:
    """按列名或从零开始的序号提取整列文本。

    功能说明:
        用数字也可以从无表头文件取列；列名区分大小写。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        列 (str | int): 列名或从 0 开始的非负列序号。
        有表头 (bool): 默认 True，将首条记录作为列名；False 表示首条也是数据。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Returns:
        list[str]: 按文件顺序排列的单元格文本列表；没有数据时返回空列表。

    Raises:
        ValueError: 参数设置无效，或表头、列数与 CSV 语法不符合要求。
        OSError: 文件无法读取。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    if isinstance(列, bool) or not isinstance(列, (int, str)):
        raise TypeError("列必须是列名或从 0 开始的整数")
    if isinstance(列, int) and 列 < 0:
        raise ValueError("列序号不能为负数")
    with 表.打开表(有表头) as (列名, 记录):
        if isinstance(列, str):
            if not 有表头 or 列 not in 列名:
                raise ValueError(f"{文件路径} 没有名为 {列!r} 的列")
            索引 = 列名.index(列)
        else:
            索引 = 列
        if 列名 and 索引 >= len(列名):
            raise ValueError(f"列序号 {索引} 超出表头范围")
        结果 = []
        for 行 in 记录:
            if 索引 >= len(行):
                raise ValueError(f"列序号 {索引} 超出记录范围")
            结果.append(行[索引])
        return 结果


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        仅标题 = 根 / "仅标题.csv"
        仅标题.write_text("编号,昵称\n", encoding="utf-8")
        无表头 = 根 / "无表头.csv"
        无表头.write_text("001,小林\n002,小周\n", encoding="utf-8")

        print("示例1：按列名")
        print(读取指定列(账号, '编号'))

        print("示例2：按列序号")
        print(读取指定列(账号, 1))

        print("示例3：没有表头")
        print(读取指定列(无表头, 0, 有表头=False))

        print("示例4：只有标题")
        print(读取指定列(仅标题, '昵称'))

        print("示例5：指定不存在的列")
        try:
            print(读取指定列(账号, '电话'))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：核对重复出现的昵称")
        from collections import Counter
        次数 = Counter(读取指定列(账号, '昵称'))
        print([名 for 名, 数 in 次数.items() if 数 > 1])
