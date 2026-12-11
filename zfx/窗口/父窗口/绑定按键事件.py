from __future__ import annotations

from typing import Any, Callable


def 绑定按键事件(窗口对象: Any, 按键名称: str, 回调函数: Callable[..., Any]) -> bool:
    """给父窗口绑定键盘按键事件。

    功能说明:
        - 这个函数用于让用户按下某个键时执行指定函数。
        - 按键名称可以写 "Escape"、"F1"、"a"，也可以写完整事件名 "<Control-s>"。
        - 回调函数可以不接收参数，也可以接收一个事件参数。
        - 绑定成功返回 True，绑定失败返回 False。

    参数
        窗口对象: 父窗口.创建() 返回的窗口对象。
        按键名称 (str): 要绑定的按键名称。
        回调函数: 按键触发时要执行的函数。

    返回值
        绑定成功返回 True；失败时返回 False。
    """
    try:
        if not callable(回调函数):
            return False
        事件名称 = _整理按键名称(按键名称)
        窗口对象.bind(事件名称, lambda 事件: _执行回调(回调函数, 事件))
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
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：绑定 Escape 键 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定按键事件(窗口, "Escape", 窗口.destroy))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：绑定 F1 键 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定按键事件(窗口, "F1", lambda: print("帮助")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：绑定字母 a 键 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定按键事件(窗口, "a", lambda: print("按下a")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：绑定组合键 Control+s =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定按键事件(窗口, "<Control-s>", lambda: print("保存")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，回调函数不是函数会返回 False =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定按键事件(窗口, "Escape", "不是函数"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例6：应用场景-按 F5 刷新窗口内容 =====")
    窗口 = 父窗口模块.创建("刷新工具", "420x260")
    print("结果:", 父窗口模块.绑定按键事件(窗口, "F5", lambda: print("刷新数据")))
    if 窗口:
        窗口.destroy()
