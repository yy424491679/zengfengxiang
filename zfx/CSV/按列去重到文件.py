"""按一列或几列组合值去重，保留第一次出现的整行。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike
from collections.abc import Sequence

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格
from zfx.文件._原子文本 import 原子文本写入

路径 = str | PathLike[str]


def 按列去重到文件(
    文件路径: 路径, 输出路径: 路径, 列: str | Sequence[str], *,
    编码: str = "utf-8-sig", 分隔符: str = ",",
) -> int:
    """按一列或几列组合值去重，保留第一次出现的整行。

    功能说明:
        文件逐条读取，已出现的键存在内存。单元格按原始文本比较，保留输入顺序。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        输出路径 (str | PathLike[str]): 完整输出文件路径。目标存在时，成功后替换原文件。
        列 (str | Sequence[str]): 用于判定相同记录的列名，或多个列名组成的序列。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Returns:
        int: 写出的不重复记录数，不含表头。

    Raises:
        ValueError: 参数设置无效，或表头、列数与 CSV 语法不符合要求。
        OSError: 文件或目录无法访问。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    键列 = 表.核对表头([列] if isinstance(列, str) else 列)
    with 表._写锁, 原子文本写入(输出路径, 编码, 换行="") as 输出:
        with 表.打开表() as (列名, 记录):
            缺少 = [键 for 键 in 键列 if 键 not in 列名]
            if 缺少:
                raise ValueError(f"{文件路径} 缺少去重列：{缺少!r}")
            索引 = [列名.index(键) for 键 in 键列]
            已有 = set()
            def 保留首次():
                for 行 in 记录:
                    组合 = tuple(行[i] for i in 索引)
                    if 组合 not in 已有:
                        已有.add(组合)
                        yield 行
            return 表.写到流(输出, 列名, 保留首次())


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        仅标题 = 根 / "仅标题.csv"
        仅标题.write_text("编号,昵称\n", encoding="utf-8")
        目标 = 根 / "输出.csv"

        print("示例1：按昵称保留首条")
        print(按列去重到文件(账号, 目标, '昵称'))

        print("示例2：组合多个列")
        print(按列去重到文件(账号, 目标, ['编号','昵称']))

        print("示例3：按编号去重")
        print(按列去重到文件(账号, 目标, '编号'))

        print("示例4：只有列名时结果为空")
        print(按列去重到文件(仅标题, 目标, '昵称'))

        print("示例5：表里没有去重字段")
        try:
            print(按列去重到文件(账号, 目标, '手机号'))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：跟踪一次名单去重的结果")
        留下 = 按列去重到文件(账号, 目标, '昵称')
        print(f'保留 {留下} 位联系人，结果保存在 {目标.name}')
