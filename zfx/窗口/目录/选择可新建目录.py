from __future__ import annotations

from typing import Optional

# 按文件运行下方示例时，也能找到同分类的函数。
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    __package__ = "zfx.窗口.目录"

from .选择 import 选择


def 选择可新建目录(标题: str = "选择或新建目录", 初始目录: Optional[str] = None) -> str:
    """打开目录选择窗口。

    功能说明:
        打开目录选择窗口，允许用户选择目录，也允许在系统窗口里新建目录，适合选择保存位置。

    Args:
        标题 (str): 目录选择窗口标题。 默认值为 '选择或新建目录'。
        初始目录 (str | None): 打开时默认显示的目录。

    Returns:
        str: 成功时返回目录路径。取消选择或失败时返回空字符串 ""。
    """
    return 选择(标题, 初始目录=初始目录, 是否必须存在=False)


if __name__ == "__main__":
    from zfx.窗口 import 目录 as 目录模块

    # ===== 示例1：选择或新建一个目录 =====
    print("结果:", 目录模块.选择可新建目录())

    # ===== 示例2：指定窗口标题 =====
    print("结果:", 目录模块.选择可新建目录("请选择结果保存目录"))

    # ===== 示例3：指定初始目录 =====
    print("结果:", 目录模块.选择可新建目录("从桌面选择", 初始目录=r"C:\Users\Administrator\Desktop"))

    # ===== 示例4：取消选择会返回空字符串 =====
    print("结果:", 目录模块.选择可新建目录("可以点击取消测试"))

    # ===== 示例5：标题传数字也会转成文本 =====
    print("结果:", 目录模块.选择可新建目录(123))

    # ===== 示例6：应用场景-让用户为批量导出结果选择新文件夹 =====
    保存目录 = 目录模块.选择可新建目录("请选择或新建导出目录")
    if 保存目录:
        print("准备保存到:", 保存目录)

