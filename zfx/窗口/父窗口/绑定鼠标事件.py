from __future__ import annotations

from typing import Any, Callable


def 绑定鼠标事件(窗口对象: Any, 鼠标事件: str, 回调函数: Callable[..., Any]) -> bool:
    """给父窗口绑定鼠标事件。

    功能说明:
        - 这个函数用于让用户点击、双击、移动鼠标时执行指定函数。
        - 鼠标事件可以写 "左键点击"、"右键点击"、"左键双击"、"鼠标移动"。
        - 也可以写 tkinter 完整事件名，例如 "<Button-1>"。
        - 绑定成功返回 True，绑定失败返回 False。

    参数
        窗口对象: 父窗口.创建() 返回的窗口对象。
        鼠标事件 (str): 要绑定的鼠标事件名称。
        回调函数: 鼠标事件触发时要执行的函数。

    返回值
        绑定成功返回 True；失败时返回 False。
    """
    try:
        if not callable(回调函数):
            return False
        事件名称 = _整理鼠标事件(鼠标事件)
        窗口对象.bind(事件名称, lambda 事件: _执行回调(回调函数, 事件))
        return True
    except Exception:
        return False


def _整理鼠标事件(鼠标事件: str) -> str:
    文本 = str(鼠标事件).strip()
    映射 = {
        "左键点击": "<Button-1>",
        "中键点击": "<Button-2>",
        "右键点击": "<Button-3>",
        "左键双击": "<Double-Button-1>",
        "右键双击": "<Double-Button-3>",
        "鼠标移动": "<Motion>",
        "进入窗口": "<Enter>",
        "离开窗口": "<Leave>",
    }
    if 文本 in 映射:
        return 映射[文本]
    if 文本.startswith("<") and 文本.endswith(">"):
        return 文本
    return 文本


def _执行回调(回调函数: Callable[..., Any], 事件: Any) -> None:
    try:
        回调函数(事件)
    except TypeError:
        回调函数()


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：绑定左键点击 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定鼠标事件(窗口, "左键点击", lambda: print("左键点击")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：绑定右键点击 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定鼠标事件(窗口, "右键点击", lambda: print("右键点击")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：绑定左键双击 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定鼠标事件(窗口, "左键双击", lambda: print("双击")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：回调函数接收鼠标坐标事件 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定鼠标事件(窗口, "左键点击", lambda 事件: print(事件.x, 事件.y)))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，回调函数不是函数会返回 False =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定鼠标事件(窗口, "左键点击", "不是函数"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例6：应用场景-鼠标进入窗口时提示 =====")
    窗口 = 父窗口模块.创建("鼠标事件", "420x260")
    print("结果:", 父窗口模块.绑定鼠标事件(窗口, "进入窗口", lambda: print("鼠标进入窗口")))
    if 窗口:
        窗口.destroy()
