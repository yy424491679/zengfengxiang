from __future__ import annotations

import time
from typing import Optional, Sequence, Tuple, Union
import tkinter as tk

窗口大小类型 = Union[str, Sequence[int]]


if __package__:
    from ._解析窗口大小 import _解析窗口大小
else:
    from _解析窗口大小 import _解析窗口大小


def 创建(
        标题: str = "窗口",
        大小: 窗口大小类型 = "800x600",
        *,
        是否居中: bool = True,
        背景颜色: Optional[str] = None,
        是否允许调整大小: bool = True,
        是否置顶: bool = False,
) -> Optional[tk.Tk]:
    """创建一个基础桌面窗口，并返回窗口对象。

    功能说明:
        创建并配置 tkinter.Tk 主窗口，可指定初始尺寸、位置、背景颜色和置顶状态。

    Args:
        标题 (str): 窗口标题，显示在窗口顶部。 默认值为 '窗口'。
        大小 (str | Sequence[int]): 窗口大小，支持 "800x600" 或 (800, 600)。 默认值为 '800x600'。
        是否居中 (bool): 是否让窗口出现在屏幕中央，默认 True。
        背景颜色 (str | None): 窗口背景颜色，例如 "white" 或 "#f5f5f5"。
        是否允许调整大小 (bool): 是否允许用户拖拽改变窗口大小，默认 True。
        是否置顶 (bool): 是否让窗口保持在其他窗口上方，默认 False。

    Returns:
        tk.Tk | None: 成功时返回 tkinter 窗口对象。失败时返回 None。

    Notes:
        调用 父窗口.启动() 或窗口对象的 mainloop() 进入消息循环。单独运行示例时使用 destroy() 释放窗口。
    """
    try:
        if not isinstance(标题, str):
            return None

        解析结果 = _解析窗口大小(大小)
        if 解析结果 is None:
            return None
        宽度, 高度 = 解析结果

        窗口对象 = tk.Tk()
        窗口对象.title(标题)

        if 是否居中:
            窗口对象.update_idletasks()
            屏幕宽度 = 窗口对象.winfo_screenwidth()
            屏幕高度 = 窗口对象.winfo_screenheight()
            左侧位置 = max((屏幕宽度 - 宽度) // 2, 0)
            顶部位置 = max((屏幕高度 - 高度) // 2, 0)
            窗口对象.geometry(f"{宽度}x{高度}+{左侧位置}+{顶部位置}")
        else:
            窗口对象.geometry(f"{宽度}x{高度}")

        if 背景颜色 is not None:
            窗口对象.configure(bg=背景颜色)

        是否可调整 = bool(是否允许调整大小)
        窗口对象.resizable(是否可调整, 是否可调整)

        if 是否置顶:
            窗口对象.attributes("-topmost", True)

        return 窗口对象
    except Exception:
        try:
            窗口对象.destroy()  # type: ignore[name-defined]
        except Exception:
            pass
        return None


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块
    print("===== 示例1：创建默认窗口 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 窗口 is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：创建指定标题和大小的窗口 =====")
    窗口 = 父窗口模块.创建("我的工具", "400x300")
    print("结果:", 窗口 is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：使用元组父窗口模块.设置大小 =====")
    窗口 = 父窗口模块.创建("元组大小窗口", (500, 350))
    print("结果:", 窗口 is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：设置背景颜色并禁止调整大小 =====")
    窗口 = 父窗口模块.创建("固定大小窗口", "360x240", 背景颜色="#f5f5f5", 是否允许调整大小=False)
    print("结果:", 窗口 is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：大小参数非法 =====")
    窗口 = 父窗口模块.创建("错误窗口", "abc")
    print("结果:", 窗口)

    print("\n===== 示例6：应用场景-创建一个简单工具窗口并显示1秒 =====")
    窗口 = 父窗口模块.创建("账号处理工具", "420x260", 背景颜色="white")
    if 窗口:
        tk.Label(窗口, text="这里可以继续添加界面元素").pack(pady=40)
        窗口.after(1000, 窗口.destroy)
        窗口.mainloop()
