"""将 CSV 的每条数据记录读成一份字符串列表。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格

路径 = str | PathLike[str]


def 读取为列表(
    文件路径: 路径, *,
    有表头: bool = True, 编码: str = "utf-8-sig", 分隔符: str = ",",
) -> list[list[str]]:
    """将 CSV 的每条数据记录读成一份字符串列表。

    功能说明:
        默认略过表头，保留单元格内的换行和编号前导零。无表头时传入 有表头=False。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        有表头 (bool): 默认 True，将首条记录作为列名；False 表示首条也是数据。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Returns:
        list[list[str]]: 每个子列表对应一条记录，空文件或只有表头时返回空列表。

    Raises:
        ValueError: 参数设置无效，或表头、列数与 CSV 语法不符合要求。
        OSError: 文件无法读取。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    with 表.打开表(有表头) as (_, 记录):
        return list(记录)


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        仅标题 = 根 / "仅标题.csv"
        仅标题.write_text("编号,昵称\n", encoding="utf-8")
        无表头 = 根 / "无表头.csv"
        无表头.write_text("001,小林\n002,小周\n", encoding="utf-8")
        列数错误 = 根 / "列数错误.csv"
        列数错误.write_text("编号,昵称\n001\n", encoding="utf-8")

        print("示例1：读取整张账号表")
        print(读取为列表(账号))

        print("示例2：第一行也作为记录")
        print(读取为列表(无表头, 有表头=False))

        print("示例3：保留编号前导零")
        print(读取为列表(账号)[0][0])

        print("示例4：只有表头")
        print(读取为列表(仅标题))

        print("示例5：查看列数错误")
        try:
            print(读取为列表(列数错误))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：将名单显示成带编号的清单")
        for 排名, (编号, 昵称) in enumerate(读取为列表(账号), 1):
            print(排名, 编号, 昵称)
