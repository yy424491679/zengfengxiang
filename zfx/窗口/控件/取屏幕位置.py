from __future__ import annotations

from typing import Any, Optional, Tuple


def 取屏幕位置(控件对象: Any) -> Optional[Tuple[int, int]]:
    """获取控件在整个屏幕上的位置。

    功能说明:
        获取控件在整个屏幕上的位置，返回结果是 (屏幕X坐标, 屏幕Y坐标)。

    Args:
        控件对象 (tk.Misc): 要读取屏幕位置的控件对象。

    Returns:
        tuple[int, int] | None: 成功时返回 (屏幕X坐标, 屏幕Y坐标)，失败返回 None。
    """
    try:
        控件对象.update_idletasks()
        return int(控件对象.winfo_rootx()), int(控件对象.winfo_rooty())
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：读取按钮屏幕位置 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.取屏幕位置(按钮))
    窗口.destroy()

    # ===== 示例2：读取 place 控件屏幕位置 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮", 是否自动布局=False)
    控件模块.设置位置(按钮, "place", X坐标=80, Y坐标=60)
    print("结果:", 控件模块.取屏幕位置(按钮))
    窗口.destroy()

    # ===== 示例3：读取标签屏幕位置 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    标签 = tk.Label(窗口, text="提示")
    标签.pack()
    print("结果:", 控件模块.取屏幕位置(标签))
    窗口.destroy()

    # ===== 示例4：窗口移动后读取控件屏幕位置 =====
    窗口 = 父窗口模块.创建("示例4", "320x220", 是否居中=False)
    父窗口模块.设置位置(窗口, 100, 120)
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.取屏幕位置(按钮))
    窗口.destroy()

    # ===== 示例5：异常情况，控件对象无效返回 None =====
    print("结果:", 控件模块.取屏幕位置(None))

    # ===== 示例6：应用场景-弹出提示前知道控件在屏幕上的位置 =====
    窗口 = 父窗口模块.创建("工具", "320x220")
    按钮 = 按钮模块.添加(窗口, "保存")
    屏幕位置 = 控件模块.取屏幕位置(按钮)
    if 屏幕位置:
        print("可以在按钮附近显示提示")
    窗口.destroy()
