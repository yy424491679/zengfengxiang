from __future__ import annotations

import tkinter as tk
from typing import Any, Optional, Sequence, Tuple, Union


窗口大小类型 = Union[str, Sequence[int]]


def 创建(
    父窗口对象: Any,
    标题: str = "子窗口",
    大小: 窗口大小类型 = "400x300",
    *,
    是否居中: bool = True,
    背景颜色: Optional[str] = None,
    是否允许调整大小: bool = True,
    是否置顶父窗口: bool = True,
) -> Optional[tk.Toplevel]:
    """
    功能说明:
        创建一个依附在父窗口上的子窗口，适合制作设置窗口、详情窗口、关于窗口等弹出的功能页面。

    参数:
        父窗口对象:
            子窗口依附的父窗口，一般是 父窗口.创建() 返回的窗口对象。
        标题:
            子窗口标题栏显示的文字。
        大小:
            子窗口大小，可以写成 "400x300"，也可以写成 (400, 300)。
        是否居中:
            True 表示创建后自动放到屏幕中间。
        背景颜色:
            子窗口背景颜色，例如 "white"、"#f5f5f5"。
        是否允许调整大小:
            True 表示允许用户拖动改变子窗口大小。
            False 表示固定子窗口大小。
        是否置顶父窗口:
            True 表示子窗口尽量显示在父窗口上方。

    返回:
        创建成功返回子窗口对象。
        创建失败返回 None。
    """
    子窗口对象 = None
    try:
        if 父窗口对象 is None:
            return None
        父窗口对象.winfo_exists()

        宽高 = _解析窗口大小(大小)
        if 宽高 is None:
            return None

        宽度, 高度 = 宽高
        子窗口对象 = tk.Toplevel(父窗口对象)
        子窗口对象.title(str(标题))
        子窗口对象.geometry(f"{宽度}x{高度}")
        子窗口对象.resizable(bool(是否允许调整大小), bool(是否允许调整大小))

        if 背景颜色 is not None:
            子窗口对象.configure(bg=背景颜色)

        if 是否置顶父窗口:
            子窗口对象.transient(父窗口对象)

        if 是否居中:
            子窗口对象.update_idletasks()
            屏幕宽度 = 子窗口对象.winfo_screenwidth()
            屏幕高度 = 子窗口对象.winfo_screenheight()
            x = max((屏幕宽度 - 宽度) // 2, 0)
            y = max((屏幕高度 - 高度) // 2, 0)
            子窗口对象.geometry(f"{宽度}x{高度}+{x}+{y}")

        return 子窗口对象
    except Exception:
        try:
            if 子窗口对象 is not None:
                子窗口对象.destroy()
        except Exception:
            pass
        return None


def _解析窗口大小(大小: 窗口大小类型) -> Optional[Tuple[int, int]]:
    try:
        if isinstance(大小, str):
            标准大小 = 大小.lower().replace(" ", "")
            if "x" not in 标准大小:
                return None
            宽度文本, 高度文本 = 标准大小.split("x", 1)
            宽度 = int(宽度文本)
            高度 = int(高度文本)
        elif isinstance(大小, Sequence) and len(大小) == 2:
            宽度 = int(大小[0])
            高度 = int(大小[1])
        else:
            return None

        if 宽度 <= 0 or 高度 <= 0:
            return None
        return 宽度, 高度
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 子窗口 as 子窗口模块, 父窗口 as 父窗口模块
    import tkinter as tk

    # ===== 示例1：基础用法，创建一个子窗口 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    子窗口 = 子窗口模块.创建(父窗口, "子窗口", "300x200")
    print(子窗口)

    # ===== 示例2：创建固定大小的子窗口 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    子窗口 = 子窗口模块.创建(父窗口, "设置", "360x240", 是否允许调整大小=False)
    print(子窗口)

    # ===== 示例3：使用元组设置子窗口大小 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    子窗口 = 子窗口模块.创建(父窗口, "详情", (420, 260))
    print(子窗口)

    # ===== 示例4：边界情况，大小格式错误会返回 None =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    print(子窗口模块.创建(父窗口, "错误窗口", "abc"))

    # ===== 示例5：异常情况，父窗口对象无效会返回 None =====
    print(子窗口模块.创建(None, "无效子窗口", "300x200"))

    # ===== 示例6：稍复杂场景，点击按钮打开设置子窗口 =====
    父窗口 = 父窗口模块.创建("主工具", "500x350")

    def 打开设置():
        设置窗口 = 子窗口模块.创建(父窗口, "设置", "360x240", 背景颜色="white")
        tk.Label(设置窗口, text="这里可以放设置项", bg="white").pack(pady=30)

    tk.Button(父窗口, text="打开设置", command=打开设置).pack(pady=30)
    # 父窗口模块.启动(父窗口)
