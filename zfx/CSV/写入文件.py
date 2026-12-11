"""把多条记录保存为一份 CSV 文件。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike
from collections.abc import Iterable
from collections.abc import Sequence
from collections.abc import Mapping

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格

路径 = str | PathLike[str]
记录类型 = Mapping[str, object] | Sequence[object]


def 写入文件(
    文件路径: 路径, 记录: Iterable[记录类型], *,
    表头: Sequence[str] | None = None, 编码: str = "utf-8-sig", 分隔符: str = ",",
) -> int:
    """把多条记录保存为一份 CSV 文件。

    功能说明:
        字典默认取第一条的键作为表头；列表行默认无表头。完整写好后再替换目标，失败会保留原文件。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        记录 (Iterable): 由字典或有序单元格序列组成的多条记录，可传生成器。
        表头 (Sequence[str] | None): 可选的列名及写出顺序。字典默认使用首条记录的键。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Returns:
        int: 实际写入的数据记录数，不含表头。None 单元格会写成空字符串。

    Raises:
        ValueError: 表头或记录列数不符合约定。
        OSError: 文件或目录无法访问。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    return 表.整表写(记录, 表头)


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        无表头 = 根 / "无表头.csv"
        无表头.write_text("001,小林\n002,小周\n", encoding="utf-8")
        目标 = 根 / "输出.csv"

        print("示例1：从字典创建账号表")
        print(写入文件(目标, [{'编号':'001', '昵称':'小林'}]))

        print("示例2：指定输出列顺序")
        print(写入文件(目标, [{'编号':'001','昵称':'小林'}], 表头=['昵称','编号']))

        print("示例3：保存无表头行")
        print(写入文件(目标, [['001', '小林']]))

        print("示例4：只保存表头")
        print(写入文件(目标, [], 表头=['编号','昵称']))

        print("示例5：列数不同，原件保留")
        try:
            print(写入文件(目标, [['甲','乙'],['丙']]))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：导出带跨行备注的报表供 Excel 打开")
        报表 = [{'编号': '001', '备注': '首行\n次行'}, {'编号': '002', '备注': '需确认,地址'}]
        print('已导出', 写入文件(目标, 报表, 编码='utf-8-sig'), '条')
