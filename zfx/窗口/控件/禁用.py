from __future__ import annotations

from typing import Any


def 禁用(控件对象: Any) -> bool:
    """禁用控件。

    功能说明:
        禁用控件，让按钮、输入框、列表框等控件暂时不能被用户操作。

    Args:
        控件对象 (tk.Misc): 要禁用的控件对象。

    Returns:
        bool: 禁用成功返回 True，控件不支持或禁用失败返回 False。
    """
    try:
        控件对象.configure(state="disabled")
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：禁用按钮 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.禁用(按钮))
    窗口.destroy()

    # ===== 示例2：禁用输入框 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    输入框 = tk.Entry(窗口)
    输入框.pack()
    print("结果:", 控件模块.禁用(输入框))
    窗口.destroy()

    # ===== 示例3：禁用后读取状态 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    控件模块.禁用(按钮)
    print("状态:", 控件模块.取状态(按钮))
    窗口.destroy()

    # ===== 示例4：标签通常不支持 state，可能返回 False =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    标签 = tk.Label(窗口, text="提示")
    标签.pack()
    print("结果:", 控件模块.禁用(标签))
    窗口.destroy()

    # ===== 示例5：异常情况，控件对象无效返回 False =====
    print("结果:", 控件模块.禁用(None))

    # ===== 示例6：应用场景-任务运行中禁用开始按钮 =====
    窗口 = 父窗口模块.创建("任务", "320x220")
    开始按钮 = 按钮模块.添加(窗口, "开始")
    任务运行中 = True
    if 任务运行中:
        控件模块.禁用(开始按钮)
    print("是否禁用:", 控件模块.取是否禁用(开始按钮))
    窗口.destroy()
