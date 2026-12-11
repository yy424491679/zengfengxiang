from __future__ import annotations

from typing import Any


def 销毁(控件对象: Any) -> bool:
    """从界面中销毁一个控件。

    功能说明:
        从界面中销毁一个控件，适合永久删除不再需要的按钮、标签、输入框等元素。

    Args:
        控件对象 (tk.Misc): 要销毁的控件对象，例如按钮、标签、输入框等。

    Returns:
        bool: 销毁成功返回 True，失败返回 False。
    """
    try:
        控件对象.destroy()
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：销毁按钮 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.销毁(按钮))
    窗口.destroy()

    # ===== 示例2：销毁标签 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    标签 = tk.Label(窗口, text="提示")
    标签.pack()
    print("结果:", 控件模块.销毁(标签))
    窗口.destroy()

    # ===== 示例3：销毁输入框 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    输入框 = tk.Entry(窗口)
    输入框.pack()
    print("结果:", 控件模块.销毁(输入框))
    窗口.destroy()

    # ===== 示例4：销毁后判断是否存在 =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    控件模块.销毁(按钮)
    print("是否存在:", 控件模块.取是否存在(按钮))
    窗口.destroy()

    # ===== 示例5：异常情况，控件对象无效返回 False =====
    print("结果:", 控件模块.销毁(None))

    # ===== 示例6：应用场景-删除临时提示标签 =====
    窗口 = 父窗口模块.创建("工具", "320x220")
    提示 = tk.Label(窗口, text="临时提示")
    提示.pack()
    if 控件模块.销毁(提示):
        print("临时提示已删除")
    窗口.destroy()
