from __future__ import annotations

from typing import Any, Callable


def 绑定鼠标事件(控件对象: Any, 鼠标事件名称: str, 回调函数: Callable[..., Any]) -> bool:
    """
    功能说明:
        给控件绑定鼠标事件，适合鼠标移入、移出、右键、双击、移动时执行指定函数。

    参数:
        控件对象:
            要绑定鼠标事件的控件对象。
        鼠标事件名称:
            可写 "移入"、"移出"、"左键单击"、"右键单击"、"双击"、"移动"，也可以写完整事件名。
        回调函数:
            鼠标事件触发时要执行的函数，可以不接收参数，也可以接收一个事件参数。

    返回:
        绑定成功返回 True，失败返回 False。
    """
    try:
        if not callable(回调函数):
            return False
        事件名称 = _整理鼠标事件名称(鼠标事件名称)
        控件对象.bind(事件名称, lambda 事件: _执行回调(回调函数, 事件))
        return True
    except Exception:
        return False


def _整理鼠标事件名称(鼠标事件名称: str) -> str:
    文本 = str(鼠标事件名称).strip()
    if 文本.startswith("<") and 文本.endswith(">"):
        return 文本
    映射 = {
        "移入": "<Enter>",
        "鼠标移入": "<Enter>",
        "移出": "<Leave>",
        "鼠标移出": "<Leave>",
        "左键": "<Button-1>",
        "左键单击": "<Button-1>",
        "右键": "<Button-3>",
        "右键单击": "<Button-3>",
        "中键": "<Button-2>",
        "中键单击": "<Button-2>",
        "双击": "<Double-Button-1>",
        "左键双击": "<Double-Button-1>",
        "移动": "<Motion>",
        "鼠标移动": "<Motion>",
    }
    return 映射.get(文本, 文本)


def _执行回调(回调函数: Callable[..., Any], 事件: Any) -> None:
    try:
        回调函数(事件)
    except TypeError:
        回调函数()


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：给按钮绑定鼠标移入事件 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.绑定鼠标事件(按钮, "移入", lambda: print("移入")))
    窗口.destroy()

    # ===== 示例2：给标签绑定左键单击 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    标签 = tk.Label(窗口, text="可点击文字")
    标签.pack()
    print("结果:", 控件模块.绑定鼠标事件(标签, "左键单击", lambda: print("点击")))
    窗口.destroy()

    # ===== 示例3：绑定右键事件 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.绑定鼠标事件(按钮, "右键单击", lambda: print("右键")))
    窗口.destroy()

    # ===== 示例4：回调函数接收事件参数 =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    标签 = tk.Label(窗口, text="移动鼠标")
    标签.pack()
    print("结果:", 控件模块.绑定鼠标事件(标签, "移动", lambda 事件: print(事件.x, 事件.y)))
    窗口.destroy()

    # ===== 示例5：异常情况，回调函数不是函数返回 False =====
    窗口 = 父窗口模块.创建("示例5", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.绑定鼠标事件(按钮, "移入", "不是函数"))
    窗口.destroy()

    # ===== 示例6：应用场景-鼠标移入标签时改变文字颜色 =====
    窗口 = 父窗口模块.创建("工具", "320x220")
    标签 = tk.Label(窗口, text="打开")
    标签.pack()
    控件模块.绑定鼠标事件(标签, "移入", lambda: 控件模块.设置文字颜色(标签, "blue"))
    控件模块.设置鼠标样式(标签, "hand2")
    print("鼠标事件已绑定")
    窗口.destroy()
