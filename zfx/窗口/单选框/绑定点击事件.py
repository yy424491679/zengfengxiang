from __future__ import annotations

from typing import Any, Callable


if __package__:
    from ._执行回调 import _执行回调
else:
    from _执行回调 import _执行回调


def 绑定点击事件(单选框对象: Any, 回调函数: Callable[..., Any]) -> bool:
    """给单选框绑定点击事件。

    功能说明:
        给单选框绑定点击事件，用户点击选择这个选项时会执行指定函数。

    Args:
        单选框对象 (tk.Radiobutton): 单选框.添加() 返回的第一个值，也就是单选框控件对象。
        回调函数 (Callable[..., Any]): 点击单选框时要执行的函数。

    Returns:
        bool: 绑定成功返回 True，失败返回 False。
    """
    try:
        if not callable(回调函数):
            return False
        单选框对象.configure(command=lambda: _执行回调(回调函数))
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 单选框 as 单选框模块, 父窗口 as 父窗口模块

    # ===== 示例1：绑定点击后打印提示 =====
    窗口 = 父窗口模块.创建()
    控件, 变量 = 单选框模块.添加(窗口, "选项")
    print("结果:", 单选框模块.绑定点击事件(控件, lambda: print("被点击")))
    窗口.destroy()

    # ===== 示例2：点击后读取当前选中值 =====
    窗口 = 父窗口模块.创建()
    控件列表, 变量 = 单选框模块.添加多个(窗口, ["A", "B"])
    print("结果:", 单选框模块.绑定点击事件(控件列表[0], lambda: print(单选框模块.取选中值(变量))))
    窗口.destroy()

    # ===== 示例3：给多个选项分别绑定点击事件 =====
    窗口 = 父窗口模块.创建()
    控件列表, 变量 = 单选框模块.添加多个(窗口, ["普通", "高级"])
    for 控件 in 控件列表:
        单选框模块.绑定点击事件(控件, lambda: print("选择变化"))
    print("结果:", True)
    窗口.destroy()

    # ===== 示例4：绑定普通函数 =====
    窗口 = 父窗口模块.创建()
    def 提示():
        print("选择了选项")
    控件, 变量 = 单选框模块.添加(窗口, "选项")
    print("结果:", 单选框模块.绑定点击事件(控件, 提示))
    窗口.destroy()

    # ===== 示例5：异常情况，回调函数不是函数返回 False =====
    窗口 = 父窗口模块.创建()
    控件, 变量 = 单选框模块.添加(窗口, "选项")
    print("结果:", 单选框模块.绑定点击事件(控件, "不是函数"))
    窗口.destroy()

    # ===== 示例6：应用场景-切换模式后刷新界面内容 =====
    窗口 = 父窗口模块.创建()
    控件列表, 变量 = 单选框模块.添加多个(窗口, [("快速", "fast"), ("稳定", "safe")])
    for 控件 in 控件列表:
        单选框模块.绑定点击事件(控件, lambda: print("当前模式:", 单选框模块.取选中值(变量)))
    print("模式切换事件已绑定")
    窗口.destroy()
