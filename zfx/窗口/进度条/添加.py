from __future__ import annotations

from typing import Any, Optional
import tkinter.ttk as ttk


def 添加(
    父容器: Any,
    *,
    最大值: float = 100,
    当前值: float = 0,
    模式: str = "确定",
    长度: int = 260,
    是否自动布局: bool = True,
) -> Optional[ttk.Progressbar]:
    """在窗口或容器中添加进度条。

    功能说明:
        - 这个函数用于添加进度条控件。
        - 适合显示下载进度、导出进度、批量处理进度等。
        - 模式支持“确定”和“循环”两种。
        - 创建失败时返回 None。

    参数
        父容器: 进度条要放到哪个窗口或容器里。
        最大值 (float): 进度条最大值，默认 100。
        当前值 (float): 进度条当前值，默认 0。
        模式 (str): 进度条模式，可写 "确定" 或 "循环"。
        长度 (int): 进度条显示长度，默认 260。
        是否自动布局 (bool): 是否创建后自动显示，默认 True。

    返回值
        成功时返回进度条对象；失败时返回 None。
    """
    try:
        最大值 = float(最大值)
        当前值 = float(当前值)
        长度 = int(长度)
        if 最大值 <= 0 or 长度 <= 0:
            return None

        ttk模式 = _整理模式(模式)
        if ttk模式 is None:
            return None

        当前值 = min(max(当前值, 0), 最大值)
        进度条对象 = ttk.Progressbar(
            父容器,
            orient="horizontal",
            mode=ttk模式,
            maximum=最大值,
            value=当前值,
            length=长度,
        )
        if 是否自动布局:
            进度条对象.pack(fill="x", padx=5, pady=5)
        return 进度条对象
    except Exception:
        return None


def _整理模式(模式: Any) -> Optional[str]:
    文本 = str(模式).strip()
    if 文本 in {"确定", "determinate", ""}:
        return "determinate"
    if 文本 in {"循环", "indeterminate"}:
        return "indeterminate"
    return None


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块, 进度条 as 进度条模块

    print("===== 示例1：添加默认进度条 =====")
    窗口 = 父窗口模块.创建("示例1", "360x220")
    print("结果:", 进度条模块.添加(窗口) is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：添加指定当前值的进度条 =====")
    窗口 = 父窗口模块.创建("示例2", "360x220")
    print("结果:", 进度条模块.添加(窗口, 当前值=30) is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：添加循环模式进度条 =====")
    窗口 = 父窗口模块.创建("示例3", "360x220")
    print("结果:", 进度条模块.添加(窗口, 模式="循环") is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：不自动布局 =====")
    窗口 = 父窗口模块.创建("示例4", "360x220")
    print("结果:", 进度条模块.添加(窗口, 是否自动布局=False) is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：最大值非法 =====")
    窗口 = 父窗口模块.创建("示例5", "360x220")
    print("结果:", 进度条模块.添加(窗口, 最大值=0))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例6：应用场景-添加一个导出进度条 =====")
    窗口 = 父窗口模块.创建("示例6", "360x220")
    进度条 = 进度条模块.添加(窗口, 最大值=200, 当前值=50, 长度=300)
    print("结果:", 进度条 is not None)
    if 窗口:
        窗口.destroy()
