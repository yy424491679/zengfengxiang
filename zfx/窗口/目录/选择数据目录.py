from __future__ import annotations

from typing import Optional

# 按文件运行下方示例时，也能找到同分类的函数。
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    __package__ = "zfx.窗口.目录"

from .选择已存在目录 import 选择已存在目录


def 选择数据目录(标题: str = "选择数据目录", 初始目录: Optional[str] = None) -> str:
    """打开目录选择窗口。

    功能说明:
        打开目录选择窗口，让用户选择已经存在的数据文件夹，适合读取一批 txt、csv、图片或项目文件。

    Args:
        标题 (str): 目录选择窗口标题。 默认值为 '选择数据目录'。
        初始目录 (str | None): 打开时默认显示的目录。

    Returns:
        str: 成功时返回数据目录路径。取消选择或失败时返回空字符串 ""。
    """
    return 选择已存在目录(标题, 初始目录=初始目录)


if __name__ == "__main__":
    from zfx.窗口 import 目录 as 目录模块

    # ===== 示例1：选择数据目录 =====
    print("结果:", 目录模块.选择数据目录())

    # ===== 示例2：指定窗口标题 =====
    print("结果:", 目录模块.选择数据目录("请选择要导入的数据目录"))

    # ===== 示例3：指定初始目录 =====
    print("结果:", 目录模块.选择数据目录("从桌面选择数据目录", 初始目录=r"C:\Users\Administrator\Desktop"))

    # ===== 示例4：取消选择会返回空字符串 =====
    print("结果:", 目录模块.选择数据目录("可以点击取消测试"))

    # ===== 示例5：标题传数字也会转成文本 =====
    print("结果:", 目录模块.选择数据目录(123))

    # ===== 示例6：应用场景-选择一个文件夹后批量读取其中的数据 =====
    数据目录 = 目录模块.选择数据目录("请选择客户资料目录")
    if 数据目录:
        print("准备扫描数据目录:", 数据目录)

