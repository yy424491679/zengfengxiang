"""在 CSV 末尾增加一条记录，文件不存在时新建。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike
from collections.abc import Sequence
from collections.abc import Mapping

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格

路径 = str | PathLike[str]
记录类型 = Mapping[str, object] | Sequence[object]


def 追加一行(
    文件路径: 路径, 记录: 记录类型, *,
    表头: Sequence[str] | None = None, 编码: str = "utf-8-sig", 分隔符: str = ",",
) -> int:
    """在 CSV 末尾增加一条记录，文件不存在时新建。

    功能说明:
        字典按已有表头顺序写入，字段不匹配会报告缺少或多出的名称。按位置传入的行必须与原表列数一致。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        记录 (Mapping | Sequence): 一条记录字典或有序的单元格序列。
        表头 (Sequence[str] | None): 可选的列名及写出顺序。字典默认使用首条记录的键。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Returns:
        int: 成功返回 1。

    Raises:
        ValueError: 表头或记录列数不符合约定。
        OSError: 文件或目录无法访问。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    return 表.追加([记录], 表头)


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        目标 = 根 / "输出.csv"

        print("示例1：新增一个账号")
        print(追加一行(账号, {'编号':'004','昵称':'小王'}))

        print("示例2：按已有表头对齐键")
        print(追加一行(账号, {'昵称':'小张','编号':'005'}))

        print("示例3：从零创建文件")
        print(追加一行(目标, ['新建', '正常'], 表头=['操作','状态']))

        print("示例4：追加含中文逗号的内容")
        print(追加一行(账号, ['006', '王,小明']))

        print("示例5：字段不匹配")
        try:
            print(追加一行(账号, {'编号':'007','电话':'示例'}))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：把执行结果作为一条审计记录")
        回执 = {'操作':'检查日报', '状态':'已完成'}
        print('新增行数', 追加一行(目标, 回执))
