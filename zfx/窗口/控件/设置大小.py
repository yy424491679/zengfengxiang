from __future__ import annotations

from typing import Any


def 设置大小(控件对象: Any, 宽度: int, 高度: int) -> bool:
    """设置控件大小。

    功能说明:
        设置控件大小，适合统一调整按钮、标签、输入框、框架等控件的宽高。

    Args:
        控件对象 (tk.Misc): 要设置大小的控件对象。
        宽度 (int): 要设置的宽度，必须大于 0。不同控件的单位可能不同。
        高度 (int): 要设置的高度，必须大于 0。不同控件的单位可能不同。

    Returns:
        bool: 设置成功返回 True，失败返回 False。
    """
    try:
        宽度 = int(宽度)
        高度 = int(高度)
        if 宽度 <= 0 or 高度 <= 0:
            return False
        try:
            控件对象.configure(width=宽度, height=高度)
            return True
        except Exception:
            控件对象.place_configure(width=宽度, height=高度)
            return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：设置按钮大小 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.设置大小(按钮, 12, 2))
    窗口.destroy()

    # ===== 示例2：设置标签大小 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    标签 = tk.Label(窗口, text="提示", bg="lightblue")
    标签.pack()
    print("结果:", 控件模块.设置大小(标签, 20, 2))
    窗口.destroy()

    # ===== 示例3：字符串数字也可以设置 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.设置大小(按钮, "12", "2"))
    窗口.destroy()

    # ===== 示例4：边界情况，宽度小于等于 0 返回 False =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.设置大小(按钮, 0, 2))
    窗口.destroy()

    # ===== 示例5：异常情况，控件对象无效返回 False =====
    print("结果:", 控件模块.设置大小(None, 100, 32))

    # ===== 示例6：应用场景-统一设置两个操作按钮大小 =====
    窗口 = 父窗口模块.创建("工具", "320x220")
    保存按钮 = 按钮模块.添加(窗口, "保存")
    取消按钮 = 按钮模块.添加(窗口, "取消")
    for 控件 in [保存按钮, 取消按钮]:
        控件模块.设置大小(控件, 12, 2)
    print("保存按钮大小:", 控件模块.取大小(保存按钮))
    窗口.destroy()
