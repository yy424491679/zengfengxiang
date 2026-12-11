from __future__ import annotations

from typing import Optional

# 按文件运行下方示例时，也能找到同分类的函数。
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    __package__ = "zfx.窗口.文件"

from .选择 import 选择


def 选择表格文件(标题: str = "选择表格文件", 初始目录: Optional[str] = None) -> str:
    """打开文件选择窗口。

    功能说明:
        打开文件选择窗口，只优先显示常见表格数据文件，适合选择 xlsx、xls、csv、tsv。

    Args:
        标题 (str): 文件选择窗口标题。 默认值为 '选择表格文件'。
        初始目录 (str | None): 打开时默认显示的目录。

    Returns:
        str: 成功时返回表格文件路径。取消选择或失败时返回空字符串 ""。
    """
    return 选择(
        标题,
        初始目录=初始目录,
        文件类型=[
            ("常见表格文件", "*.xlsx;*.xls;*.csv;*.tsv"),
            ("Excel文件", "*.xlsx;*.xls"),
            ("CSV文件", "*.csv"),
            ("所有文件", "*.*"),
        ],
    )


if __name__ == "__main__":
    from zfx.窗口 import 文件 as 文件模块

    # ===== 示例1：选择表格文件 =====
    print("结果:", 文件模块.选择表格文件())

    # ===== 示例2：指定窗口标题 =====
    print("结果:", 文件模块.选择表格文件("请选择库存表"))

    # ===== 示例3：指定初始目录 =====
    print("结果:", 文件模块.选择表格文件("从桌面选择表格", 初始目录=r"C:\Users\Administrator\Desktop"))

    # ===== 示例4：取消选择会返回空字符串 =====
    print("结果:", 文件模块.选择表格文件("可以点击取消测试"))

    # ===== 示例5：标题传数字也会转成文本 =====
    print("结果:", 文件模块.选择表格文件(123))

    # ===== 示例6：应用场景-选择要导入的库存 Excel =====
    表格路径 = 文件模块.选择表格文件("请选择库存汇总表")
    if 表格路径:
        print("准备导入表格:", 表格路径)
