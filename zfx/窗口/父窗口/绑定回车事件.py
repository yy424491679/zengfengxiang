from __future__ import annotations

from typing import Any, Callable


if __package__:
    from ._执行回调 import _执行回调
else:
    from _执行回调 import _执行回调


def 绑定回车事件(窗口对象: Any, 回调函数: Callable[..., Any]) -> bool:
    """给父窗口绑定回车键事件。

    功能说明:
        这个函数用于让用户按下 Enter 回车键时执行指定函数。
        常用于登录、搜索、提交表单等场景。
        回调函数可以不接收参数，也可以接收一个事件参数。
        绑定成功返回 True，绑定失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。
        回调函数 (Callable[..., Any]): 按下回车键时要执行的函数。

    Returns:
        bool: 绑定成功返回 True。失败时返回 False。
    """
    try:
        if not callable(回调函数):
            return False
        窗口对象.bind("<Return>", lambda 事件: _执行回调(回调函数, 事件))
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：绑定回车键打印内容 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定回车事件(窗口, lambda: print("按下回车")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：绑定回车键关闭窗口 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定回车事件(窗口, 窗口.destroy))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：回调函数接收事件参数 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定回车事件(窗口, lambda 事件: print(事件.keysym)))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，可以重复绑定新的回车事件 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    父窗口模块.绑定回车事件(窗口, lambda: print("第一次"))
    print("结果:", 父窗口模块.绑定回车事件(窗口, lambda: print("第二次")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，回调函数不是函数会返回 False =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.绑定回车事件(窗口, "不是函数"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例6：应用场景-回车提交搜索 =====")
    窗口 = 父窗口模块.创建("搜索工具", "420x260")
    print("结果:", 父窗口模块.绑定回车事件(窗口, lambda: print("开始搜索")))
    if 窗口:
        窗口.destroy()
