"""读取 CSV 第一条有效记录中的列名。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格

路径 = str | PathLike[str]


def 读取表头(
    文件路径: 路径, *,
    编码: str = "utf-8-sig", 分隔符: str = ",",
) -> list[str]:
    """读取 CSV 第一条有效记录中的列名。

    功能说明:
        仅解析表头，忽略前面的空白行；列名重复或为空时指出原因。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Returns:
        list[str]: 按原顺序返回列名，空文件返回空列表。

    Raises:
        ValueError: 参数设置无效，或表头、列数与 CSV 语法不符合要求。
        OSError: 文件无法读取。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    with 表.打开表() as (列名, _):
        return 列名


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        仅标题 = 根 / "仅标题.csv"
        仅标题.write_text("编号,昵称\n", encoding="utf-8")
        制表 = 根 / "制表.csv"
        制表.write_text("编号\t昵称\n001\t小林\n", encoding="utf-8")
        重复表头 = 根 / "重复表头.csv"
        重复表头.write_text("编号,编号\n1,2\n", encoding="utf-8")
        空表 = 根 / "空表.csv"
        空表.write_text("", encoding="utf-8")

        print("示例1：查看账号表的列名")
        print(读取表头(账号))

        print("示例2：查看只有标题的表")
        print(读取表头(仅标题))

        print("示例3：空文件")
        print(读取表头(空表))

        print("示例4：读取制表符格式")
        print(读取表头(制表, 分隔符="\t"))

        print("示例5：识别重复列名")
        try:
            print(读取表头(重复表头))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：导入订单前检查必需字段")
        列名 = 读取表头(账号)
        缺少 = set(['编号', '昵称', '金额']).difference(列名)
        print('需补充的列', sorted(缺少))
