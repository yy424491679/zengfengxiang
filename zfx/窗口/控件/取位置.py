from __future__ import annotations

from typing import Any, Optional, Tuple


def 取位置(控件对象: Any) -> Optional[Tuple[int, int]]:
    """获取控件在父容器里的位置。

    功能说明:
        获取控件在父容器里的位置，返回结果是 (X坐标, Y坐标)。

    Args:
        控件对象 (tk.Misc): 要读取位置的控件对象，例如按钮、标签、输入框等。

    Returns:
        tuple[int, int] | None: 成功时返回 (X坐标, Y坐标)，失败返回 None。
    """
    try:
        控件对象.update_idletasks()
        return int(控件对象.winfo_x()), int(控件对象.winfo_y())
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：读取按钮位置 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.取位置(按钮))
    窗口.destroy()

    # ===== 示例2：读取 place 布局控件位置 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮", 是否自动布局=False)
    控件模块.设置位置(按钮, "place", X坐标=80, Y坐标=60)
    print("结果:", 控件模块.取位置(按钮))
    窗口.destroy()

    # ===== 示例3：读取标签位置 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    标签 = tk.Label(窗口, text="提示")
    标签.pack()
    print("结果:", 控件模块.取位置(标签))
    窗口.destroy()

    # ===== 示例4：隐藏控件后位置可能由系统决定 =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    控件模块.隐藏(按钮)
    print("结果:", 控件模块.取位置(按钮))
    窗口.destroy()

    # ===== 示例5：异常情况，控件对象无效返回 None =====
    print("结果:", 控件模块.取位置(None))

    # ===== 示例6：应用场景-判断按钮是否在左上角附近 =====
    窗口 = 父窗口模块.创建("工具", "320x220")
    按钮 = 按钮模块.添加(窗口, "保存")
    位置 = 控件模块.取位置(按钮)
    if 位置 and 位置[0] < 50:
        print("按钮靠近左侧")
    窗口.destroy()
