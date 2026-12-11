from __future__ import annotations

from typing import Any, List, Optional, Sequence
import tkinter.ttk as ttk


def 添加(
    父容器: Any,
    列名列表: Sequence[Any] = ("值",),
    *,
    高度: int = 10,
    是否自动布局: bool = True,
) -> Optional[ttk.Treeview]:
    """在窗口或容器中添加表格。

    功能说明:
        - 这个函数用于添加一个基础表格控件。
        - 表格适合显示多行多列数据，例如账号列表、商品列表、日志列表。
        - 当前版本只做稳定常用的表头、行、列、选中操作。
        - 创建失败时返回 None。

    参数
        父容器: 表格要放到哪个窗口或容器里。
        列名列表 (Sequence[Any]): 表格列名列表，例如 ["账号", "状态", "积分"]。
        高度 (int): 表格可视行数，默认 10。
        是否自动布局 (bool): 是否创建后自动显示，默认 True。

    返回值
        成功时返回表格对象；失败时返回 None。
    """
    try:
        高度 = int(高度)
        if 高度 <= 0:
            return None

        整理后列名 = _整理列名列表(列名列表)
        if not 整理后列名:
            整理后列名 = ["值"]

        表格对象 = ttk.Treeview(父容器, columns=tuple(整理后列名), show="headings", height=高度, selectmode="browse")
        for 列名 in 整理后列名:
            表格对象.heading(列名, text=列名)
            表格对象.column(列名, width=120, anchor="center")

        表格对象._zfx_表格列名列表 = list(整理后列名)

        if 是否自动布局:
            表格对象.pack(fill="both", expand=True, padx=5, pady=5)
        return 表格对象
    except Exception:
        return None


def _整理列名列表(列名列表: Any) -> List[str]:
    if isinstance(列名列表, (str, bytes)):
        return [str(列名列表)]
    try:
        return [str(列名) for 列名 in 列名列表 if str(列名) != ""]
    except Exception:
        return []


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块, 表格 as 表格模块

    print("===== 示例1：添加默认单列表格 =====")
    窗口 = 父窗口模块.创建("示例1", "420x260")
    print("结果:", 表格模块.添加(窗口) is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：添加多列表格 =====")
    窗口 = 父窗口模块.创建("示例2", "420x260")
    print("结果:", 表格模块.添加(窗口, ["账号", "状态", "积分"]) is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：指定显示行数 =====")
    窗口 = 父窗口模块.创建("示例3", "420x260")
    print("结果:", 表格模块.添加(窗口, ["名称", "数量"], 高度=5) is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：不自动布局 =====")
    窗口 = 父窗口模块.创建("示例4", "420x260")
    print("结果:", 表格模块.添加(窗口, ["A", "B"], 是否自动布局=False) is not None)
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：高度非法 =====")
    窗口 = 父窗口模块.创建("示例5", "420x260")
    print("结果:", 表格模块.添加(窗口, ["A", "B"], 高度=0))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例6：应用场景-创建账号列表表格 =====")
    窗口 = 父窗口模块.创建("示例6", "480x300")
    表格 = 表格模块.添加(窗口, ["账号", "状态", "积分"], 高度=8)
    print("结果:", 表格 is not None)
    if 窗口:
        窗口.destroy()

