from __future__ import annotations

from typing import Optional

# 按文件运行下方示例时，也能找到同分类的函数。
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    __package__ = "zfx.窗口.文件"

from .选择保存路径 import 选择保存路径


def 选择保存表格路径(
    标题: str = "选择表格保存路径",
    初始目录: Optional[str] = None,
    默认文件名: str = "数据.csv",
) -> str:
    """打开保存文件窗口。

    功能说明:
        打开保存文件窗口，让用户选择表格数据保存路径，默认使用 .csv 后缀。

    Args:
        标题 (str): 保存窗口标题。 默认值为 '选择表格保存路径'。
        初始目录 (str | None): 打开时默认显示的目录。
        默认文件名 (str): 保存窗口里默认显示的文件名。

    Returns:
        str: 成功时返回保存路径。取消选择或失败时返回空字符串 ""。
    """
    return 选择保存路径(
        标题,
        初始目录=初始目录,
        默认文件名=默认文件名,
        默认后缀=".csv",
        文件类型=[
            ("CSV文件", "*.csv"),
            ("Excel文件", "*.xlsx"),
            ("TSV文件", "*.tsv"),
            ("所有文件", "*.*"),
        ],
    )


if __name__ == "__main__":
    from zfx.窗口 import 文件 as 文件模块

    # ===== 示例1：选择表格保存路径 =====
    print("结果:", 文件模块.选择保存表格路径())

    # ===== 示例2：指定默认文件名 =====
    print("结果:", 文件模块.选择保存表格路径(默认文件名="库存.csv"))

    # ===== 示例3：指定窗口标题 =====
    print("结果:", 文件模块.选择保存表格路径("保存库存表"))

    # ===== 示例4：指定初始目录 =====
    print("结果:", 文件模块.选择保存表格路径("保存到桌面", 初始目录=r"C:\Users\Administrator\Desktop"))

    # ===== 示例5：取消选择会返回空字符串 =====
    print("结果:", 文件模块.选择保存表格路径("可以点击取消测试"))

    # ===== 示例6：应用场景-选择数据导出位置 =====
    导出路径 = 文件模块.选择保存表格路径("请选择导出位置", 默认文件名="处理结果.csv")
    if 导出路径:
        print("准备导出表格到:", 导出路径)
