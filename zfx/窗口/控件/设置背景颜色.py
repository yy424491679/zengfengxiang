from __future__ import annotations

from typing import Any


def 设置背景颜色(控件对象: Any, 颜色: str) -> bool:
    """设置控件背景颜色。

    功能说明:
        设置控件背景颜色，适合给按钮、标签、输入框、多行文本框等控件换背景色。

    Args:
        控件对象 (tk.Misc): 要设置背景颜色的控件对象。
        颜色 (str): 背景颜色，例如 "white"、"red"、"#f5f5f5"。

    Returns:
        bool: 设置成功返回 True，控件不支持或设置失败返回 False。
    """
    try:
        控件对象.configure(bg=str(颜色))
        return True
    except Exception:
        try:
            控件对象.configure(background=str(颜色))
            return True
        except Exception:
            return False


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：设置按钮背景颜色 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.设置背景颜色(按钮, "white"))
    窗口.destroy()

    # ===== 示例2：设置标签背景颜色 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    标签 = tk.Label(窗口, text="提示")
    标签.pack()
    print("结果:", 控件模块.设置背景颜色(标签, "lightblue"))
    窗口.destroy()

    # ===== 示例3：使用十六进制颜色 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    按钮 = 按钮模块.添加(窗口, "保存")
    控件模块.设置背景颜色(按钮, "#f5f5f5")
    print("背景:", 控件模块.取背景颜色(按钮))
    窗口.destroy()

    # ===== 示例4：边界情况，颜色名无效返回 False =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.设置背景颜色(按钮, "不存在的颜色"))
    窗口.destroy()

    # ===== 示例5：异常情况，控件对象无效返回 False =====
    print("结果:", 控件模块.设置背景颜色(None, "white"))

    # ===== 示例6：应用场景-把提示标签设置成浅黄色 =====
    窗口 = 父窗口模块.创建("工具", "320x220")
    提示 = tk.Label(窗口, text="处理中")
    提示.pack()
    控件模块.设置背景颜色(提示, "#fff5cc")
    print("背景:", 控件模块.取背景颜色(提示))
    窗口.destroy()
