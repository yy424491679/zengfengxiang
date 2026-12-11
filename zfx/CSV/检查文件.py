"""检查表头、列数和 CSV 引号格式，并报告出错记录的起始行。"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from os import PathLike
import csv

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from zfx.CSV._表格 import 表格

路径 = str | PathLike[str]


def 检查文件(
    文件路径: 路径, *,
    有表头: bool = True, 最多问题数: int = 100, 编码: str = "utf-8-sig", 分隔符: str = ",",
) -> dict:
    """检查表头、列数和 CSV 引号格式，并报告出错记录的起始行。

    功能说明:
        只读扫描。列数错误会继续检查；引号语法错误会结束扫描。问题条目限制条数，问题数仍记录全部已发现的问题。

    Args:
        文件路径 (str | PathLike[str]): 要读取或写入的 CSV 路径；父目录应已存在。
        有表头 (bool): 默认 True，将首条记录作为列名；False 表示首条也是数据。
        最多问题数 (int): 最多保留多少条问题详情，必须为正整数，默认 100。
        编码 (str): 默认 utf-8-sig，读取时兼容有、无 BOM 的 UTF-8；新文件适合用 Windows Excel 打开。
        分隔符 (str): 分隔各单元格的单个字符，默认英文逗号，可传入制表符。

    Returns:
        dict: 含 有效、表头、数据行数、问题数 和 问题 的字典。问题条目包含 行号 和 原因。文件或编码读取失败会报告异常。

    Raises:
        ValueError: 参数设置无效。
        OSError: 文件无法读取。
    """
    表 = 表格(文件路径, 编码, 分隔符)
    表.正整数(最多问题数, "最多问题数")
    报告 = {"有效": True, "表头": [], "数据行数": 0, "问题数": 0, "问题": []}
    def 记问题(位置, 原因):
        报告["有效"] = False
        报告["问题数"] += 1
        if len(报告["问题"]) < 最多问题数:
            报告["问题"].append({"行号": 位置, "原因": 原因})
    with 表.路径.open(encoding=编码, newline="") as 源:
        读头 = csv.reader(源, delimiter=分隔符, strict=True)
        宽度 = None
        while True:
            起点 = 读头.line_num + 1
            try:
                行 = next(读头)
            except StopIteration:
                break
            except csv.Error as 错:
                记问题(起点, f"CSV 格式有误：{错}")
                break
            if not 行:
                continue
            if 宽度 is None:
                宽度 = len(行)
                if 有表头:
                    报告["表头"] = 行
                    try:
                        表.核对表头(行)
                    except ValueError as 错:
                        记问题(起点, str(错))
                    continue
            报告["数据行数"] += 1
            if len(行) != 宽度:
                记问题(起点, f"有 {len(行)} 列，预期 {宽度} 列")
    return 报告


if __name__ == "__main__":
    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        账号 = 根 / "账号.csv"
        账号.write_text("编号,昵称\n001,小林\n002,小周\n003,小林\n", encoding="utf-8")
        重复表头 = 根 / "重复表头.csv"
        重复表头.write_text("编号,编号\n1,2\n", encoding="utf-8")
        列数错误 = 根 / "列数错误.csv"
        列数错误.write_text("编号,昵称\n001\n", encoding="utf-8")
        空表 = 根 / "空表.csv"
        空表.write_text("", encoding="utf-8")

        print("示例1：检查正常表格")
        print(检查文件(账号))

        print("示例2：显示列数异常的位置")
        print(检查文件(列数错误)['问题'])

        print("示例3：检查重复列名")
        print(检查文件(重复表头)['问题'])

        print("示例4：忽略空白物理行")
        print(检查文件(空表)['数据行数'])

        print("示例5：限制返回条目数")
        try:
            print(检查文件(账号, 最多问题数=0))
        except (ValueError, OSError) as 错误:
            print(错误)

        print("示例6：导入前分出正常和待复核的文件")
        for 文件 in [账号, 列数错误, 重复表头]:
            报告 = 检查文件(文件)
            print(文件.name, '可导入' if 报告['有效'] else 报告['问题'])
