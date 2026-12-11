from __future__ import annotations

from typing import Any


def 退出全屏(窗口对象: Any) -> bool:
    """让父窗口退出全屏模式。

    功能说明:
        这个函数用于把全屏显示的父窗口恢复为普通窗口。
        常用于用户完成演示、退出大屏模式等场景。
        即使窗口当前不是全屏，调用后通常也会保持普通窗口状态。
        设置成功返回 True，设置失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        bool: 设置成功返回 True。失败时返回 False。
    """
    try:
        窗口对象.attributes("-fullscreen", False)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：全屏后退出全屏 =====")
    窗口 = 父窗口模块.创建("全屏", "400x300")
    父窗口模块.全屏(窗口)
    print("结果:", 父窗口模块.退出全屏(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：普通窗口调用退出全屏 =====")
    窗口 = 父窗口模块.创建("普通窗口", "400x300")
    print("结果:", 父窗口模块.退出全屏(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：固定大小窗口退出全屏 =====")
    窗口 = 父窗口模块.创建("固定", "400x300", 是否允许调整大小=False)
    父窗口模块.全屏(窗口)
    print("结果:", 父窗口模块.退出全屏(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，重复退出全屏通常也会返回 True =====")
    窗口 = 父窗口模块.创建("重复退出", "400x300")
    父窗口模块.退出全屏(窗口)
    print("结果:", 父窗口模块.退出全屏(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.退出全屏(None))

    print("\n===== 示例6：应用场景-按业务状态退出展示模式 =====")
    窗口 = 父窗口模块.创建("展示模式", "800x500")
    父窗口模块.全屏(窗口)
    展示结束 = True
    if 展示结束:
        print("退出结果:", 父窗口模块.退出全屏(窗口))
    if 窗口:
        窗口.destroy()
