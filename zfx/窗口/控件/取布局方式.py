from __future__ import annotations

from typing import Any, Optional


def 取布局方式(控件对象: Any) -> Optional[str]:
    """获取控件当前使用的布局方式。

    功能说明:
        获取控件当前使用的布局方式，适合判断控件是用 pack、grid 还是 place 摆放的。

    Args:
        控件对象 (tk.Misc): 要读取布局方式的控件对象，例如按钮、标签、输入框等。

    Returns:
        str | None: 成功时返回 "pack"、"grid"、"place" 或空字符串。失败返回 None。
    """
    try:
        return str(控件对象.winfo_manager())
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：读取 pack 布局方式 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.取布局方式(按钮))
    窗口.destroy()

    # ===== 示例2：读取 grid 布局方式 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    标签 = tk.Label(窗口, text="用户名")
    控件模块.设置位置(标签, "grid", 行=0, 列=0)
    print("结果:", 控件模块.取布局方式(标签))
    窗口.destroy()

    # ===== 示例3：读取 place 布局方式 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮", 是否自动布局=False)
    控件模块.设置位置(按钮, "place", X坐标=20, Y坐标=30)
    print("结果:", 控件模块.取布局方式(按钮))
    窗口.destroy()

    # ===== 示例4：边界情况，未布局控件返回空字符串 =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮", 是否自动布局=False)
    print("结果:", repr(控件模块.取布局方式(按钮)))
    窗口.destroy()

    # ===== 示例5：异常情况，控件对象无效返回 None =====
    print("结果:", 控件模块.取布局方式(None))

    # ===== 示例6：应用场景-隐藏前记录控件布局方式 =====
    窗口 = 父窗口模块.创建("工具", "320x220")
    按钮 = 按钮模块.添加(窗口, "保存")
    布局方式 = 控件模块.取布局方式(按钮)
    print("当前布局:", 布局方式)
    窗口.destroy()
