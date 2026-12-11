from __future__ import annotations

from typing import Any, Callable


def 绑定按键事件(控件对象: Any, 按键名称: str, 回调函数: Callable[..., Any]) -> bool:
    """
    功能说明:
        给控件绑定键盘按键事件，适合在输入框、按钮、多行文本框等控件上响应按键。

    参数:
        控件对象:
            要绑定按键事件的控件对象。
        按键名称:
            要绑定的按键名称，可以写 "Escape"、"F1"、"a"，也可以写完整事件名 "<Control-s>"。
        回调函数:
            按键触发时要执行的函数，可以不接收参数，也可以接收一个事件参数。

    返回:
        绑定成功返回 True，失败返回 False。
    """
    try:
        if not callable(回调函数):
            return False
        事件名称 = _整理按键名称(按键名称)
        控件对象.bind(事件名称, lambda 事件: _执行回调(回调函数, 事件))
        return True
    except Exception:
        return False


def _整理按键名称(按键名称: str) -> str:
    文本 = str(按键名称).strip()
    if 文本.startswith("<") and 文本.endswith(">"):
        return 文本
    if len(文本) == 1:
        return f"<KeyPress-{文本}>"
    return f"<{文本}>"


def _执行回调(回调函数: Callable[..., Any], 事件: Any) -> None:
    try:
        回调函数(事件)
    except TypeError:
        回调函数()


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：给按钮绑定 Escape 键 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.绑定按键事件(按钮, "Escape", lambda: print("退出")))
    窗口.destroy()

    # ===== 示例2：给输入框绑定 F1 键 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    输入框 = tk.Entry(窗口)
    输入框.pack()
    print("结果:", 控件模块.绑定按键事件(输入框, "F1", lambda: print("帮助")))
    窗口.destroy()

    # ===== 示例3：绑定 Ctrl+s 组合键 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    输入框 = tk.Entry(窗口)
    输入框.pack()
    print("结果:", 控件模块.绑定按键事件(输入框, "<Control-s>", lambda: print("保存")))
    窗口.destroy()

    # ===== 示例4：回调函数接收事件参数 =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    输入框 = tk.Entry(窗口)
    输入框.pack()
    print("结果:", 控件模块.绑定按键事件(输入框, "a", lambda 事件: print(事件.keysym)))
    窗口.destroy()

    # ===== 示例5：异常情况，回调函数不是函数返回 False =====
    窗口 = 父窗口模块.创建("示例5", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.绑定按键事件(按钮, "F1", "不是函数"))
    窗口.destroy()

    # ===== 示例6：应用场景-输入框按 F5 刷新数据 =====
    窗口 = 父窗口模块.创建("工具", "320x220")
    输入框 = tk.Entry(窗口)
    输入框.pack()
    控件模块.绑定按键事件(输入框, "F5", lambda: print("刷新数据"))
    控件模块.聚焦(输入框)
    print("按键事件已绑定")
    窗口.destroy()
