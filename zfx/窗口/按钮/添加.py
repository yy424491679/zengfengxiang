from __future__ import annotations

from typing import Any, Callable, Optional
import tkinter as tk


def 添加(
    父容器: Any,
    文本: str = "按钮",
    点击事件: Optional[Callable[[], None]] = None,
    *,
    宽度: Optional[int] = None,
    高度: Optional[int] = None,
    是否自动布局: bool = True,
) -> Optional[tk.Button]:
    """在窗口或容器中添加按钮。

    功能说明:
        这个函数用于在界面上添加一个可以点击的按钮。
        可以传入点击事件，用户点击按钮时会执行该函数。
        默认会自动使用 pack() 布局显示。
        创建失败时返回 None。

    Args:
        父容器 (tk.Misc): 按钮要放到哪个窗口或容器里。
        文本 (str): 按钮上显示的文字。 默认值为 '按钮'。
        点击事件 (Callable[[], None] | None): 按钮被点击时执行的函数。 默认值为 None。
        宽度 (int | None): 按钮宽度，单位为字符宽度。 默认值为 None。
        高度 (int | None): 按钮高度，单位大致按文本行数计算。 默认值为 None。
        是否自动布局 (bool): 是否创建后自动显示，默认 True。

    Returns:
        tk.Button | None: 成功时返回按钮控件对象。失败时返回 None。
    """
    try:
        参数 = {"text": str(文本)}
        if 点击事件 is not None:
            if not callable(点击事件):
                return None
            参数["command"] = 点击事件
        if 宽度 is not None:
            参数["width"] = int(宽度)
        if 高度 is not None:
            参数["height"] = int(高度)
        按钮 = tk.Button(父容器, **参数)
        if 是否自动布局:
            按钮.pack(padx=5, pady=5)
        return 按钮
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 下拉框 as 下拉框模块, 信息框 as 信息框模块, 列表框 as 列表框模块, 复选框 as 复选框模块, 多行文本框 as 多行文本框模块, 子窗口 as 子窗口模块, 按钮 as 按钮模块, 控件 as 控件模块, 文件 as 文件模块, 标签 as 标签模块, 父窗口 as 父窗口模块, 目录 as 目录模块, 输入框 as 输入框模块
    print("===== 示例1：添加普通按钮 =====")
    窗口 = 父窗口模块.创建("示例", "300x180")
    print("结果:", 按钮模块.添加(窗口, "开始") is not None)
    窗口.destroy()

    print("\n===== 示例2：添加带点击事件的按钮 =====")
    窗口 = 父窗口模块.创建("示例", "300x180")
    print("结果:", 按钮模块.添加(窗口, "点击", lambda: print("被点击")) is not None)
    窗口.destroy()

    print("\n===== 示例3：设置按钮宽度 =====")
    窗口 = 父窗口模块.创建("示例", "300x180")
    print("结果:", 按钮模块.添加(窗口, "宽按钮", 宽度=20) is not None)
    窗口.destroy()

    print("\n===== 示例4：不自动布局 =====")
    窗口 = 父窗口模块.创建("示例", "300x180")
    按钮 = 按钮模块.添加(窗口, "稍后布局", 是否自动布局=False)
    print("结果:", 按钮 is not None)
    窗口.destroy()

    print("\n===== 示例5：父容器无效 =====")
    print("结果:", 按钮模块.添加(object(), "按钮"))

    print("\n===== 示例6：应用场景-添加开始处理按钮 =====")
    窗口 = 父窗口模块.创建("工具", "320x200")
    print("结果:", 按钮模块.添加(窗口, "开始处理", lambda: print("开始处理")) is not None)
    窗口.destroy()
