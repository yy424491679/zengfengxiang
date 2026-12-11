from __future__ import annotations

from typing import Any, Optional
import tkinter as tk


def 添加(
    父容器: Any,
    标题: str = "分组",
    *,
    宽度: Optional[int] = None,
    高度: Optional[int] = None,
    是否自动布局: bool = True,
) -> Optional[tk.LabelFrame]:
    """在窗口或容器中添加分组框。

    功能说明:
        这个函数用于添加一个带标题边框的容器。
        分组框适合把一组相关控件放在一起，例如“账号设置”“网络设置”“导出设置”。
        返回的是分组框对象，后面可以继续往里面添加标签、输入框、按钮等控件。
        创建失败时返回 None。

    Args:
        父容器 (tk.Misc): 分组框要放到哪个窗口或容器里。
        标题 (str): 分组框顶部显示的标题文字。 默认值为 '分组'。
        宽度 (int | None): 分组框宽度，默认不固定。
        高度 (int | None): 分组框高度，默认不固定。
        是否自动布局 (bool): 是否创建后自动显示，默认 True。

    Returns:
        tk.LabelFrame | None: 成功时返回分组框对象。失败时返回 None。
    """
    try:
        分组框对象 = tk.LabelFrame(父容器, text=str(标题))

        if 宽度 is not None:
            宽度 = int(宽度)
            if 宽度 <= 0:
                return None
            分组框对象.configure(width=宽度)

        if 高度 is not None:
            高度 = int(高度)
            if 高度 <= 0:
                return None
            分组框对象.configure(height=高度)

        if 宽度 is not None or 高度 is not None:
            分组框对象.pack_propagate(False)

        if 是否自动布局:
            分组框对象.pack(fill="x", padx=5, pady=5)
        return 分组框对象
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 分组框 as 分组框模块, 父窗口 as 父窗口模块

    print("===== 示例1：添加默认分组框 =====")
    窗口 = 父窗口模块.创建("示例1", "320x220")
    print("结果:", 分组框模块.添加(窗口) is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：添加自定义标题分组框 =====")
    窗口 = 父窗口模块.创建("示例2", "320x220")
    print("结果:", 分组框模块.添加(窗口, "账号设置") is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：添加固定大小分组框 =====")
    窗口 = 父窗口模块.创建("示例3", "320x220")
    分组框 = 分组框模块.添加(窗口, "固定区域", 宽度=220, 高度=120)
    print("结果:", 分组框 is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：不自动布局，后面自己布局 =====")
    窗口 = 父窗口模块.创建("示例4", "320x220")
    分组框 = 分组框模块.添加(窗口, "稍后布局", 是否自动布局=False)
    print("结果:", 分组框 is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：父容器无效 =====")
    print("结果:", 分组框模块.添加(object(), "测试"))

    print("\n===== 示例6：应用场景-创建账号信息分组框 =====")
    窗口 = 父窗口模块.创建("示例6", "360x260")
    分组框 = 分组框模块.添加(窗口, "账号信息", 宽度=280, 高度=140)
    print("结果:", 分组框 is not None)
    if 窗口:
        窗口.destroy()

