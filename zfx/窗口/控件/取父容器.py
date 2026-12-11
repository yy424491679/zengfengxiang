from __future__ import annotations

from typing import Any, Optional


def 取父容器(控件对象: Any) -> Optional[Any]:
    """获取控件所在的父容器。

    功能说明:
        获取控件所在的父容器，适合知道某个按钮、标签、输入框放在哪个窗口或框架里。

    Args:
        控件对象 (tk.Misc): 要读取父容器的控件对象。

    Returns:
        Any | None: 成功时返回父容器对象，失败返回 None。
    """
    try:
        父容器路径 = 控件对象.winfo_parent()
        if not 父容器路径:
            return None
        return 控件对象.nametowidget(父容器路径)
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：获取按钮的父容器 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.取父容器(按钮) == 窗口)
    窗口.destroy()

    # ===== 示例2：获取标签的父容器 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    标签 = tk.Label(窗口, text="提示")
    标签.pack()
    print("结果:", 控件模块.取父容器(标签) == 窗口)
    窗口.destroy()

    # ===== 示例3：获取框架内按钮的父容器 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    框架 = tk.Frame(窗口)
    框架.pack()
    按钮 = 按钮模块.添加(框架, "按钮")
    print("结果:", 控件模块.取父容器(按钮) == 框架)
    窗口.destroy()

    # ===== 示例4：窗口本身通常没有父容器 =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    print("结果:", 控件模块.取父容器(窗口))
    窗口.destroy()

    # ===== 示例5：异常情况，控件对象无效返回 None =====
    print("结果:", 控件模块.取父容器(None))

    # ===== 示例6：应用场景-通过控件找到它所在的窗口区域 =====
    窗口 = 父窗口模块.创建("工具", "320x220")
    按钮 = 按钮模块.添加(窗口, "保存")
    父容器 = 控件模块.取父容器(按钮)
    if 父容器:
        print("找到父容器")
    窗口.destroy()
