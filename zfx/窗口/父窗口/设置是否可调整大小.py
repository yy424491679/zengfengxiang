from __future__ import annotations

from typing import Any


def 设置是否可调整大小(窗口对象: Any, 是否允许调整大小: bool = True) -> bool:
    """设置父窗口是否允许用户拖拽改变大小。

    功能说明:
        这个函数用于控制父窗口能不能被用户拖大或拖小。
        True 表示允许调整大小。
        False 表示固定窗口大小。
        设置成功返回 True，设置失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。
        是否允许调整大小 (bool): True 表示允许，False 表示禁止。 默认值为 True。

    Returns:
        bool: 设置成功返回 True。失败时返回 False。
    """
    try:
        是否允许 = bool(是否允许调整大小)
        窗口对象.resizable(是否允许, 是否允许)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：允许调整窗口大小 =====")
    窗口 = 父窗口模块.创建(是否允许调整大小=False)
    print("结果:", 父窗口模块.设置是否可调整大小(窗口, True))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：禁止调整窗口大小 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置是否可调整大小(窗口, False))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：不传第二个参数默认允许调整 =====")
    窗口 = 父窗口模块.创建(是否允许调整大小=False)
    print("结果:", 父窗口模块.设置是否可调整大小(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，传入0会当作 False =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置是否可调整大小(窗口, 0))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.设置是否可调整大小(None, True))

    print("\n===== 示例6：应用场景-登录窗口固定大小 =====")
    窗口 = 父窗口模块.创建("登录", "360x240")
    print("固定结果:", 父窗口模块.设置是否可调整大小(窗口, False))
    if 窗口:
        窗口.destroy()
