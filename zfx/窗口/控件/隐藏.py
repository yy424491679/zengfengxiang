from __future__ import annotations

from typing import Any


def 隐藏(控件对象: Any) -> bool:
    """临时隐藏控件但不销毁它。

    功能说明:
        临时隐藏控件但不销毁它，适合暂时收起按钮、标签、输入框等界面元素。

    Args:
        控件对象 (tk.Misc): 要隐藏的控件对象，例如按钮、标签、输入框等。

    Returns:
        bool: 隐藏成功返回 True，失败返回 False。
    """
    try:
        布局方式 = 控件对象.winfo_manager()
        if 布局方式 == "pack":
            控件对象._zfx_布局方式 = "pack"
            控件对象._zfx_布局参数 = 控件对象.pack_info()
            控件对象.pack_forget()
            return True
        if 布局方式 == "grid":
            控件对象._zfx_布局方式 = "grid"
            控件对象._zfx_布局参数 = 控件对象.grid_info()
            控件对象.grid_forget()
            return True
        if 布局方式 == "place":
            控件对象._zfx_布局方式 = "place"
            控件对象._zfx_布局参数 = 控件对象.place_info()
            控件对象.place_forget()
            return True
        return False
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：隐藏 pack 布局的按钮 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 控件模块.隐藏(按钮))
    窗口.destroy()

    # ===== 示例2：隐藏 grid 布局的标签 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    标签 = tk.Label(窗口, text="用户名")
    控件模块.设置位置(标签, "grid", 行=0, 列=0)
    print("结果:", 控件模块.隐藏(标签))
    窗口.destroy()

    # ===== 示例3：隐藏 place 布局的按钮 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮", 是否自动布局=False)
    控件模块.设置位置(按钮, "place", X坐标=20, Y坐标=30)
    print("结果:", 控件模块.隐藏(按钮))
    窗口.destroy()

    # ===== 示例4：边界情况，未布局控件隐藏会返回 False =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮", 是否自动布局=False)
    print("结果:", 控件模块.隐藏(按钮))
    窗口.destroy()

    # ===== 示例5：异常情况，控件对象无效返回 False =====
    print("结果:", 控件模块.隐藏(None))

    # ===== 示例6：应用场景-任务未开始时隐藏停止按钮 =====
    窗口 = 父窗口模块.创建("任务", "320x220")
    停止按钮 = 按钮模块.添加(窗口, "停止")
    任务运行中 = False
    if not 任务运行中:
        控件模块.隐藏(停止按钮)
    print("停止按钮已隐藏")
    窗口.destroy()
