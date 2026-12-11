from __future__ import annotations

from tkinter import filedialog
from typing import Optional


def 选择(标题: str = "选择目录", 初始目录: Optional[str] = None, 是否必须存在: Optional[bool] = None) -> str:
    """打开目录选择窗口，并返回用户选择的目录路径。

    功能说明:
        这个函数用于让用户从电脑中选择一个文件夹。
        用户选择目录后，返回该目录的完整路径。
        用户取消选择或发生异常时返回空字符串。
        常用于选择输出目录、数据目录、下载目录等。
        是否必须存在=True 时，只允许选择已经存在的目录。
        是否必须存在=False 时，系统目录窗口通常允许用户新建目录。

    Args:
        标题 (str): 目录选择窗口标题。 默认值为 '选择目录'。
        初始目录 (str | None): 打开时默认显示的目录。
        是否必须存在 (bool | None): 是否要求目录必须已经存在，默认 None 表示使用系统默认行为。

    Returns:
        str: 成功时返回目录路径。取消或失败时返回空字符串 ""。
    """
    try:
        参数 = {"title": str(标题)}
        if 初始目录:
            参数["initialdir"] = str(初始目录)
        if 是否必须存在 is not None:
            参数["mustexist"] = bool(是否必须存在)
        return filedialog.askdirectory(**参数)
    except Exception:
        return ""


if __name__ == "__main__":
    from zfx.窗口 import 目录 as 目录模块

    print("===== 示例1：选择任意目录 =====")
    print("结果:", 目录模块.选择())

    print("\n===== 示例2：选择输出目录 =====")
    print("结果:", 目录模块.选择("请选择输出目录"))

    print("\n===== 示例3：指定初始目录 =====")
    print("结果:", 目录模块.选择("从桌面选择", 初始目录=r"C:\Users\Administrator\Desktop"))

    print("\n===== 示例4：要求目录必须已经存在 =====")
    print("结果:", 目录模块.选择("请选择已有目录", 是否必须存在=True))

    print("\n===== 示例5：标题传数字也会转文本 =====")
    print("结果:", 目录模块.选择(123))

    print("\n===== 示例6：应用场景-选择批量处理结果保存目录 =====")
    保存目录 = 目录模块.选择("请选择结果保存目录", 是否必须存在=False)
    print("选择结果:", 保存目录)

