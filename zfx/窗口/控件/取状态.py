from __future__ import annotations

from typing import Any, Optional


def 取状态(控件对象: Any) -> Optional[str]:
    """获取控件当前状态。

    功能说明:
        获取控件当前状态，适合判断按钮、输入框、列表框等控件是否可操作。

    Args:
        控件对象 (tk.Misc): 要读取状态的控件对象。

    Returns:
        str | None: 成功时返回状态字符串，常见结果有 "normal"、"disabled"。失败返回 None。
    """
    try:
        return str(控件对象.cget("state"))
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：读取按钮默认状态 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("状态:", 控件模块.取状态(按钮))
    窗口.destroy()

    # ===== 示例2：禁用后读取状态 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    控件模块.禁用(按钮)
    print("状态:", 控件模块.取状态(按钮))
    窗口.destroy()

    # ===== 示例3：读取输入框状态 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    输入框 = tk.Entry(窗口)
    输入框.pack()
    print("状态:", 控件模块.取状态(输入框))
    窗口.destroy()

    # ===== 示例4：标签通常没有 state，可能返回 None =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    标签 = tk.Label(窗口, text="提示")
    标签.pack()
    print("状态:", 控件模块.取状态(标签))
    窗口.destroy()

    # ===== 示例5：异常情况，控件对象无效返回 None =====
    print("状态:", 控件模块.取状态(None))

    # ===== 示例6：应用场景-禁用状态时不允许重复操作 =====
    窗口 = 父窗口模块.创建("任务", "320x220")
    按钮 = 按钮模块.添加(窗口, "开始")
    控件模块.禁用(按钮)
    if 控件模块.取状态(按钮) == "disabled":
        print("按钮暂时不可用")
    窗口.destroy()
