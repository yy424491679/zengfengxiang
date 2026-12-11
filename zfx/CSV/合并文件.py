"""按输入顺序合并多份带表头的 CSV 文件。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike
from collections.abc import Iterable
import csv
import os

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格
from zfx.文件._原子文本 import 原子文本写入

路径 = str | PathLike[str]


def 合并文件(
    文件列表: Iterable[路径], 输出路径: 路径, *,
    编码: str = "utf-8-sig", 分隔符: str = ",",
) -> int:
    """按输入顺序合并多份带表头的 CSV 文件。

    功能说明:
        跳过完全空的文件；各表列名必须一致。列顺序不同时对齐到第一份表，整个输出只保留一份表头。

    Args:
        文件列表 (Iterable[str | PathLike[str]]): 依次读取的 CSV 路径，读写使用同一编码和分隔符。
        输出路径 (str | PathLike[str]): 完整输出文件路径。目标存在时，成功后替换原文件。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Returns:
        int: 写出的数据记录数。没有输入路径会报告错误。

    Raises:
        ValueError: 参数设置无效，或表头、列数与 CSV 语法不符合要求。
        OSError: 文件或目录无法访问。
    """
    表 = 表格(输出路径, 编码, 分隔符)
    if isinstance(文件列表, (str, bytes, os.PathLike)):
        raise TypeError("文件列表应是一组路径")
    基准列 = []
    数量 = 0
    有输入 = False
    with 表格._写锁, 原子文本写入(输出路径, 编码, 换行="") as 输出:
        写头 = csv.writer(输出, delimiter=表.分隔符)
        for 路径名 in 文件列表:
            有输入 = True
            with 表格(路径名, 编码, 分隔符).打开表() as (列名, 记录):
                if not 列名:
                    continue
                if not 基准列:
                    基准列 = 列名
                    写头.writerow(基准列)
                if set(基准列) != set(列名):
                    raise ValueError(f"{路径名} 的表头与第一份表不同：{列名!r}，预期 {基准列!r}")
                编号表 = {键: i for i, 键 in enumerate(列名)}
                顺序 = [编号表[键] for 键 in 基准列]
                for 行 in 记录:
                    写头.writerow([行[i] for i in 顺序])
                    数量 += 1
        if not 有输入:
            raise ValueError("至少需要一份输入文件")
    return 数量


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        仅标题 = 根 / "仅标题.csv"
        仅标题.write_text("编号,昵称\n", encoding="utf-8")
        含逗号 = 根 / "含逗号.csv"
        含逗号.write_text("编号,昵称\n001,\"林,小明\"\n", encoding="utf-8")
        多行字段 = 根 / "多行字段.csv"
        多行字段.write_text("编号,备注\n001,\"第一行\n第二行\"\n", encoding="utf-8")
        列序不同 = 根 / "列序不同.csv"
        列序不同.write_text("昵称,编号\n小唐,007\n", encoding="utf-8")
        空表 = 根 / "空表.csv"
        空表.write_text("", encoding="utf-8")
        目标 = 根 / "输出.csv"

        print("示例1：合并两份名单")
        print(合并文件([账号, 含逗号], 目标))

        print("示例2：忽略完全空的文件")
        print(合并文件([空表, 账号], 目标))

        print("示例3：只有标题")
        print(合并文件([仅标题], 目标))

        print("示例4：顺序不同会对齐")
        print(合并文件([账号, 列序不同], 目标))

        print("示例5：不同字段的表不能合并")
        try:
            print(合并文件([账号, 多行字段], 目标))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：依次汇总日报并核对数量")
        来源 = [含逗号, 列序不同, 账号]
        print('来源', len(来源), '份，汇总', 合并文件(来源, 目标), '条')
