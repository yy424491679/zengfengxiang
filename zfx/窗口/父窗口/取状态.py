from __future__ import annotations

from typing import Any, Optional


def 取状态(窗口对象: Any) -> Optional[str]:
    """获取父窗口当前显示状态。

    功能说明:
        这个函数用于读取父窗口当前是普通、最小化、隐藏还是最大化状态。
        常见返回值包括 "normal"、"iconic"、"withdrawn"、"zoomed"。
        不同系统返回值可能略有差异。
        窗口对象无效或读取失败时返回 None。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        str | None: 成功时返回窗口状态字符串。失败时返回 None。
    """
    try:
        return str(窗口对象.state())
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：读取普通窗口状态 =====")
    窗口 = 父窗口模块.创建("普通窗口", "400x300")
    print("结果:", 父窗口模块.取状态(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：最小化后读取状态 =====")
    窗口 = 父窗口模块.创建("最小化", "400x300")
    父窗口模块.最小化(窗口)
    print("结果:", 父窗口模块.取状态(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：隐藏后读取状态 =====")
    窗口 = 父窗口模块.创建("隐藏", "400x300")
    父窗口模块.隐藏(窗口)
    print("结果:", 父窗口模块.取状态(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：最大化后读取状态 =====")
    窗口 = 父窗口模块.创建("最大化", "400x300")
    父窗口模块.最大化(窗口)
    print("结果:", 父窗口模块.取状态(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 None =====")
    print("结果:", 父窗口模块.取状态(None))

    print("\n===== 示例6：应用场景-窗口隐藏时先显示出来 =====")
    窗口 = 父窗口模块.创建("状态判断", "400x300")
    父窗口模块.隐藏(窗口)
    if 父窗口模块.取状态(窗口) == "withdrawn":
        父窗口模块.显示(窗口)
        print("窗口已经重新显示")
    if 窗口:
        窗口.destroy()
