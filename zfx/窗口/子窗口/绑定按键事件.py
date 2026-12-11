from __future__ import annotations

from typing import Any, Callable


def 绑定按键事件(子窗口对象: Any, 按键名称: str, 回调函数: Callable[..., Any]) -> bool:
    """
    功能说明:
        给子窗口绑定键盘按键事件，适合按 Esc 关闭子窗口、按 F5 刷新详情、按 Ctrl+S 保存设置。

    参数:
        子窗口对象:
            由 子窗口.创建() 创建出来的子窗口对象。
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
        子窗口对象.bind(事件名称, lambda 事件: _执行回调(回调函数, 事件))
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
    from zfx.窗口 import 子窗口 as 子窗口模块, 父窗口 as 父窗口模块

    # ===== 示例1：绑定 Escape 键关闭子窗口 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.绑定按键事件(窗口, "Escape", 窗口.destroy))
    父窗口.destroy()

    # ===== 示例2：绑定 F1 键显示帮助 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.绑定按键事件(窗口, "F1", lambda: print("帮助")))
    父窗口.destroy()

    # ===== 示例3：绑定字母 a 键 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.绑定按键事件(窗口, "a", lambda: print("按下 a")))
    父窗口.destroy()

    # ===== 示例4：绑定 Ctrl+S 保存 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.绑定按键事件(窗口, "<Control-s>", lambda: print("保存")))
    父窗口.destroy()

    # ===== 示例5：异常情况，回调函数不是函数返回 False =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.绑定按键事件(窗口, "Escape", "不是函数"))
    父窗口.destroy()

    # ===== 示例6：应用场景-按 F5 刷新详情窗口 =====
    父窗口 = 父窗口模块.创建("主窗口", "500x350")
    详情窗口 = 子窗口模块.创建(父窗口, "详情")
    子窗口模块.绑定按键事件(详情窗口, "F5", lambda: print("刷新详情"))
    print("按键事件已绑定")
    父窗口.destroy()
