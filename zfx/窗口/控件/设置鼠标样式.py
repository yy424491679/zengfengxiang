from __future__ import annotations

from typing import Any


def 设置鼠标样式(控件对象: Any, 样式: str = "hand2") -> bool:
    """设置鼠标移动到控件上时显示的样式。

    功能说明:
        设置鼠标移动到控件上时显示的样式，适合让按钮、标签等控件看起来更像可点击元素。

    Args:
        控件对象 (tk.Misc): 要设置鼠标样式的控件对象。
        样式 (str): 鼠标样式名称，例如 "hand2"、"arrow"、"xterm"、"watch"。 默认值为 'hand2'。

    Returns:
        bool: 设置成功返回 True，控件不支持或设置失败返回 False。
    """
    try:
        控件对象.configure(cursor=str(样式))
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：设置按钮鼠标为手形 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.设置鼠标样式(按钮, "hand2"))
    窗口.destroy()

    # ===== 示例2：设置标签鼠标为手形 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    标签 = tk.Label(窗口, text="可点击文字")
    标签.pack()
    print("结果:", 控件模块.设置鼠标样式(标签, "hand2"))
    窗口.destroy()

    # ===== 示例3：设置输入框鼠标样式 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    输入框 = tk.Entry(窗口)
    输入框.pack()
    print("结果:", 控件模块.设置鼠标样式(输入框, "xterm"))
    窗口.destroy()

    # ===== 示例4：默认参数就是手形鼠标 =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.设置鼠标样式(按钮))
    窗口.destroy()

    # ===== 示例5：异常情况，控件对象无效返回 False =====
    print("结果:", 控件模块.设置鼠标样式(None, "hand2"))

    # ===== 示例6：应用场景-让可点击标签显示手形鼠标 =====
    窗口 = 父窗口模块.创建("工具", "320x220")
    链接标签 = tk.Label(窗口, text="打开官网")
    链接标签.pack()
    控件模块.设置鼠标样式(链接标签, "hand2")
    print("鼠标样式:", 控件模块.取鼠标样式(链接标签))
    窗口.destroy()
