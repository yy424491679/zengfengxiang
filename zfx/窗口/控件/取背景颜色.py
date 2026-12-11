from __future__ import annotations

from typing import Any, Optional


def 取背景颜色(控件对象: Any) -> Optional[str]:
    """获取控件当前背景颜色。

    功能说明:
        获取控件当前背景颜色，适合检查按钮、标签、输入框等控件的背景颜色。

    Args:
        控件对象 (tk.Misc): 要读取背景颜色的控件对象。

    Returns:
        str | None: 成功时返回颜色字符串，失败返回 None。
    """
    try:
        return str(控件对象.cget("background"))
    except Exception:
        try:
            return str(控件对象.cget("bg"))
        except Exception:
            return None


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 控件 as 控件模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：读取按钮背景颜色 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("背景:", 控件模块.取背景颜色(按钮))
    窗口.destroy()

    # ===== 示例2：读取标签背景颜色 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    标签 = tk.Label(窗口, text="提示", bg="lightblue")
    标签.pack()
    print("背景:", 控件模块.取背景颜色(标签))
    窗口.destroy()

    # ===== 示例3：设置后读取背景颜色 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    控件模块.设置背景颜色(按钮, "#f5f5f5")
    print("背景:", 控件模块.取背景颜色(按钮))
    窗口.destroy()

    # ===== 示例4：禁用控件也可以读取背景颜色 =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    控件模块.禁用(按钮)
    print("背景:", 控件模块.取背景颜色(按钮))
    窗口.destroy()

    # ===== 示例5：异常情况，控件对象无效返回 None =====
    print("背景:", 控件模块.取背景颜色(None))

    # ===== 示例6：应用场景-背景为浅黄时表示提示区域 =====
    窗口 = 父窗口模块.创建("工具", "320x220")
    提示 = tk.Label(窗口, text="提示", bg="#fff5cc")
    提示.pack()
    if 控件模块.取背景颜色(提示) == "#fff5cc":
        print("这是提示区域")
    窗口.destroy()
