from __future__ import annotations

from typing import Any, Callable


if __package__:
    from ._执行回调 import _执行回调
    from ._整理按键名称 import _整理按键名称
else:
    from _执行回调 import _执行回调
    from _整理按键名称 import _整理按键名称


def 绑定按键事件(输入框对象: Any, 按键名称: str, 回调函数: Callable[..., Any]) -> bool:
    """给输入框绑定指定键盘按键事件。

    功能说明:
        给输入框绑定指定键盘按键事件，适合按 Escape 清空、按 F1 帮助、按 Ctrl+s 保存。

    Args:
        输入框对象 (tk.Entry): 由 输入框.添加() 创建出来的输入框对象。
        按键名称 (str): 要绑定的按键名称，可以写 "Escape"、"F1"、"a"，也可以写完整事件名 "<Control-s>"。
        回调函数 (Callable[..., Any]): 按键触发时要执行的函数，可以不接收参数，也可以接收一个事件参数。

    Returns:
        bool: 绑定成功返回 True，失败返回 False。
    """
    try:
        if not callable(回调函数):
            return False
        事件名称 = _整理按键名称(按键名称)
        输入框对象.bind(事件名称, lambda 事件: _执行回调(回调函数, 事件))
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 输入框 as 输入框模块, 父窗口 as 父窗口模块

    # ===== 示例1：绑定 Escape 键 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    输入框 = 输入框模块.添加(窗口, "内容")
    print("结果:", 输入框模块.绑定按键事件(输入框, "Escape", lambda: 输入框模块.清空(输入框)))
    窗口.destroy()

    # ===== 示例2：绑定 F1 键 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    输入框 = 输入框模块.添加(窗口)
    print("结果:", 输入框模块.绑定按键事件(输入框, "F1", lambda: print("显示帮助")))
    窗口.destroy()

    # ===== 示例3：绑定字母 a 键 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    输入框 = 输入框模块.添加(窗口)
    print("结果:", 输入框模块.绑定按键事件(输入框, "a", lambda: print("按下 a")))
    窗口.destroy()

    # ===== 示例4：绑定 Ctrl+s 组合键 =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    输入框 = 输入框模块.添加(窗口)
    print("结果:", 输入框模块.绑定按键事件(输入框, "<Control-s>", lambda: print("保存")))
    窗口.destroy()

    # ===== 示例5：异常情况，回调函数不是函数返回 False =====
    窗口 = 父窗口模块.创建("示例5", "320x220")
    输入框 = 输入框模块.添加(窗口)
    print("结果:", 输入框模块.绑定按键事件(输入框, "F1", "不是函数"))
    窗口.destroy()

    # ===== 示例6：应用场景-输入框按 Escape 快速清空 =====
    窗口 = 父窗口模块.创建("清空", "320x220")
    输入框 = 输入框模块.添加(窗口, "可以按 Escape 清空")
    输入框模块.绑定按键事件(输入框, "Escape", lambda: 输入框模块.清空(输入框))
    输入框模块.聚焦(输入框)
    print("快捷键已绑定")
    窗口.destroy()
