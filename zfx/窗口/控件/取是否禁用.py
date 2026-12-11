from __future__ import annotations

from typing import Any, Optional


def 取是否禁用(控件对象: Any) -> Optional[bool]:
    """判断控件是否处于禁用状态。

    功能说明:
        判断控件是否处于禁用状态，适合检查按钮、输入框、列表框等控件能不能操作。

    Args:
        控件对象 (tk.Misc): 要判断的控件对象。

    Returns:
        bool | None: 禁用返回 True，未禁用返回 False。判断失败返回 None。
    """
    try:
        return str(控件对象.cget("state")) == "disabled"
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：按钮默认不是禁用状态 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.取是否禁用(按钮))
    窗口.destroy()

    # ===== 示例2：按钮禁用后返回 True =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    控件模块.禁用(按钮)
    print("结果:", 控件模块.取是否禁用(按钮))
    窗口.destroy()

    # ===== 示例3：输入框禁用后返回 True =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    输入框 = tk.Entry(窗口)
    输入框.pack()
    控件模块.禁用(输入框)
    print("结果:", 控件模块.取是否禁用(输入框))
    窗口.destroy()

    # ===== 示例4：标签通常没有 state，可能返回 None =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    标签 = tk.Label(窗口, text="提示")
    标签.pack()
    print("结果:", 控件模块.取是否禁用(标签))
    窗口.destroy()

    # ===== 示例5：异常情况，控件对象无效返回 None =====
    print("结果:", 控件模块.取是否禁用(None))

    # ===== 示例6：应用场景-控件禁用时提示用户等待 =====
    窗口 = 父窗口模块.创建("任务", "320x220")
    按钮 = 按钮模块.添加(窗口, "开始")
    控件模块.禁用(按钮)
    if 控件模块.取是否禁用(按钮):
        print("请等待任务完成")
    窗口.destroy()
