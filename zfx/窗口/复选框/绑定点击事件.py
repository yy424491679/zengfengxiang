from __future__ import annotations

from typing import Any, Callable


if __package__:
    from ._取控件 import _取控件
else:
    from _取控件 import _取控件


def 绑定点击事件(复选框对象: Any, 回调函数: Callable[[], Any]) -> bool:
    """给复选框绑定点击事件。

    功能说明:
        给复选框绑定点击事件，让用户勾选或取消勾选时自动执行指定函数。

    Args:
        复选框对象 (tk.Checkbutton | tuple | list): 复选框.添加() 返回的第一个值，也就是复选框控件对象。
        回调函数 (Callable[[], Any]): 用户点击复选框后要执行的函数，这个函数不需要接收参数。

    Returns:
        bool: 绑定成功返回 True。绑定失败返回 False。
    """
    try:
        if not callable(回调函数):
            return False
        复选框对象 = _取控件(复选框对象)
        复选框对象.configure(command=回调函数)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 复选框 as 复选框模块, 父窗口 as 父窗口模块

    # ===== 示例1：绑定点击后打印提示 =====
    窗口 = 父窗口模块.创建()
    控件, 变量 = 复选框模块.添加(窗口, "启用")
    print("结果:", 复选框模块.绑定点击事件(控件, lambda: print("复选框被点击")))
    窗口.destroy()

    # ===== 示例2：点击后读取当前状态 =====
    窗口 = 父窗口模块.创建()
    控件, 变量 = 复选框模块.添加(窗口, "记住密码")
    print("结果:", 复选框模块.绑定点击事件(控件, lambda: print("状态:", 复选框模块.取状态(变量))))
    窗口.destroy()

    # ===== 示例3：直接传入添加结果也可以 =====
    窗口 = 父窗口模块.创建()
    复选框结果 = 复选框模块.添加(窗口, "覆盖文件")
    print("结果:", 复选框模块.绑定点击事件(复选框结果, lambda: print("点击覆盖文件")))
    窗口.destroy()

    # ===== 示例4：边界情况，可以重新绑定新的点击事件 =====
    窗口 = 父窗口模块.创建()
    控件, 变量 = 复选框模块.添加(窗口, "启用")
    复选框模块.绑定点击事件(控件, lambda: print("第一次绑定"))
    print("结果:", 复选框模块.绑定点击事件(控件, lambda: print("第二次绑定")))
    窗口.destroy()

    # ===== 示例5：异常情况，回调函数不是函数会返回 False =====
    窗口 = 父窗口模块.创建()
    控件, 变量 = 复选框模块.添加(窗口, "启用")
    print("结果:", 复选框模块.绑定点击事件(控件, "不是函数"))
    窗口.destroy()

    # ===== 示例6：应用场景-勾选代理时切换配置状态 =====
    窗口 = 父窗口模块.创建()
    控件, 变量 = 复选框模块.添加(窗口, "启用代理")

    def 切换代理():
        if 复选框模块.取状态(变量):
            print("代理已启用")
        else:
            print("代理已关闭")

    复选框模块.绑定点击事件(控件, 切换代理)
    窗口.destroy()
