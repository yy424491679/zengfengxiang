from __future__ import annotations

from typing import Any


def 刷新(窗口对象: Any) -> bool:
    """立即刷新父窗口界面。

    功能说明:
        这个函数用于让父窗口立刻处理等待中的界面更新。
        常用于修改控件内容、窗口大小、窗口状态后立即刷新显示。
        内部调用窗口对象的 update_idletasks() 和 update()。
        刷新成功返回 True，刷新失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        bool: 刷新成功返回 True。失败时返回 False。
    """
    try:
        窗口对象.update_idletasks()
        窗口对象.update()
        return True
    except Exception:
        return False


if __name__ == "__main__":
    import tkinter as tk

    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：刷新普通窗口 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.刷新(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：修改标题后刷新 =====")
    窗口 = 父窗口模块.创建("旧标题", "400x300")
    父窗口模块.设置标题(窗口, "新标题")
    print("结果:", 父窗口模块.刷新(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：添加标签后刷新 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    tk.Label(窗口, text="新标签").pack()
    print("结果:", 父窗口模块.刷新(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：隐藏后刷新 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    父窗口模块.隐藏(窗口)
    print("结果:", 父窗口模块.刷新(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.刷新(None))

    print("\n===== 示例6：应用场景-循环任务中刷新界面 =====")
    窗口 = 父窗口模块.创建("进度窗口", "420x260")
    tk.Label(窗口, text="任务进行中").pack()
    print("刷新结果:", 父窗口模块.刷新(窗口))
    if 窗口:
        窗口.destroy()
