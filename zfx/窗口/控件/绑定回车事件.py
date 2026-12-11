from __future__ import annotations

from typing import Any, Callable


def 绑定回车事件(控件对象: Any, 回调函数: Callable[..., Any]) -> bool:
    """
    功能说明:
        给控件绑定回车键事件，适合输入框回车提交、按钮回车确认等场景。

    参数:
        控件对象:
            要绑定回车事件的控件对象。
        回调函数:
            按下回车时要执行的函数，可以不接收参数，也可以接收一个事件参数。

    返回:
        绑定成功返回 True，失败返回 False。
    """
    try:
        if not callable(回调函数):
            return False
        控件对象.bind("<Return>", lambda 事件: _执行回调(回调函数, 事件))
        return True
    except Exception:
        return False


def _执行回调(回调函数: Callable[..., Any], 事件: Any) -> None:
    try:
        回调函数(事件)
    except TypeError:
        回调函数()


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：给按钮绑定回车事件 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "确定")
    print("结果:", 控件模块.绑定回车事件(按钮, lambda: print("确认")))
    窗口.destroy()

    # ===== 示例2：给输入框绑定回车事件 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    输入框 = tk.Entry(窗口)
    输入框.pack()
    print("结果:", 控件模块.绑定回车事件(输入框, lambda: print("提交")))
    窗口.destroy()

    # ===== 示例3：回调函数接收事件参数 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    输入框 = tk.Entry(窗口)
    输入框.pack()
    print("结果:", 控件模块.绑定回车事件(输入框, lambda 事件: print(事件.keysym)))
    窗口.destroy()

    # ===== 示例4：绑定后让控件聚焦 =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    输入框 = tk.Entry(窗口)
    输入框.pack()
    控件模块.绑定回车事件(输入框, lambda: print("提交"))
    print("聚焦:", 控件模块.聚焦(输入框))
    窗口.destroy()

    # ===== 示例5：异常情况，回调函数不是函数返回 False =====
    窗口 = 父窗口模块.创建("示例5", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.绑定回车事件(按钮, "不是函数"))
    窗口.destroy()

    # ===== 示例6：应用场景-登录输入框按回车提交 =====
    窗口 = 父窗口模块.创建("登录", "320x220")
    输入框 = tk.Entry(窗口)
    输入框.pack()
    控件模块.绑定回车事件(输入框, lambda: print("提交登录"))
    控件模块.聚焦(输入框)
    print("回车提交已设置")
    窗口.destroy()
