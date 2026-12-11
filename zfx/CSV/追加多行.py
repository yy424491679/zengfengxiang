"""把一批新记录追加到 CSV 末尾。"""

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


def 追加多行(
    文件路径: 路径, 记录: Iterable[记录类型], *,
    表头: Sequence[str] | None = None, 编码: str = "utf-8-sig", 分隔符: str = ",",
) -> int:
    """把一批新记录追加到 CSV 末尾。

    功能说明:
        先验证本批次再写入，后面的数据有误时原文件保持完整。仅读取现有表头和文件尾。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        记录 (Iterable): 由字典或有序单元格序列组成的多条记录，可传生成器。
        表头 (Sequence[str] | None): 可选的列名及写出顺序。字典默认使用首条记录的键。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Returns:
        int: 实际追加的数据记录数，不含表头。

    Raises:
        ValueError: 表头或记录列数不符合约定。
        OSError: 文件或目录无法访问。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    return 表.追加(记录, 表头)


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        目标 = 根 / "输出.csv"

        print("示例1：向已有表追加两个账号")
        print(追加多行(账号, [{'昵称':'小方','编号':'004'},{'编号':'005','昵称':'小韩'}]))

        print("示例2：从生成器追加")
        print(追加多行(账号, ([str(i), '访客'] for i in range(2))))

        print("示例3：空批次")
        print(追加多行(账号, []))

        print("示例4：追加带双引号和换行的值")
        print(追加多行(账号, [['008', '引号\"和\n换行']]))

        print("示例5：同批第二行多了一列")
        try:
            print(追加多行(账号, [['009','甲'],['010','乙','多余']]))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：分批收集订单后一次追加")
        新订单 = [{'单号':str(i).zfill(4),'金额':i * 10} for i in (1,2,3)]
        print('写入订单', 追加多行(目标, 新订单))
