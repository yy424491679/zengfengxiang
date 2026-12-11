from __future__ import annotations

import tkinter as tk
from typing import Any, Optional, Tuple


def 取屏幕大小(窗口对象: Any = None) -> Optional[Tuple[int, int]]:
    """获取当前屏幕的宽度和高度。

    功能说明:
        这个函数用于读取电脑屏幕的分辨率大小。
        返回结果是 (屏幕宽度, 屏幕高度) 这种元组。
        可以传入父窗口对象，也可以不传。
        获取失败时返回 None。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel | None): 可选参数，可以传入 父窗口.创建() 返回的窗口对象。 默认值为 None。

    Returns:
        tuple[int, int] | None: 成功时返回 (屏幕宽度, 屏幕高度)。失败时返回 None。
    """
    临时窗口 = None
    try:
        if 窗口对象 is None:
            临时窗口 = tk.Tk()
            临时窗口.withdraw()
            窗口对象 = 临时窗口

        return int(窗口对象.winfo_screenwidth()), int(窗口对象.winfo_screenheight())
    except Exception:
        return None
    finally:
        if 临时窗口 is not None:
            try:
                临时窗口.destroy()
            except Exception:
                pass


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：不传窗口对象，直接获取屏幕大小 =====")
    print("结果:", 父窗口模块.取屏幕大小())

    print("\n===== 示例2：传入窗口对象获取屏幕大小 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.取屏幕大小(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：和窗口大小一起对比 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("屏幕大小:", 父窗口模块.取屏幕大小(窗口))
    print("窗口大小:", 父窗口模块.取大小(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，窗口隐藏后也可以读取屏幕大小 =====")
    窗口 = 父窗口模块.创建("隐藏窗口", "400x300")
    父窗口模块.隐藏(窗口)
    print("结果:", 父窗口模块.取屏幕大小(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，无效对象会返回 None =====")
    print("结果:", 父窗口模块.取屏幕大小("不是窗口"))

    print("\n===== 示例6：应用场景-根据屏幕大小决定窗口尺寸 =====")
    屏幕大小 = 父窗口模块.取屏幕大小()
    if 屏幕大小 and 屏幕大小[0] >= 1920:
        print("适合创建较大的工具窗口")
    else:
        print("适合创建普通大小窗口")
