from __future__ import annotations

from typing import Any, List, Optional, Sequence, Tuple
import tkinter as tk


def 添加多个(
    父容器: Any,
    选项列表: Sequence[Any],
    默认值: Any = None,
    *,
    是否自动布局: bool = True,
) -> Optional[Tuple[List[tk.Radiobutton], tk.StringVar]]:
    """
    功能说明:
        一次添加一组单选框，让用户在多个选项中只能选择一个，适合性别、模式、支付方式等场景。

    参数:
        父容器:
            单选框要放到哪个窗口或容器里。
        选项列表:
            选项内容，例如 ["男", "女"]，也可以写 [("显示文字", "实际值")]。
        默认值:
            默认选中的值，不传则默认都不选中。
        是否自动布局:
            是否创建后自动显示，默认 True。

    返回:
        成功时返回 (单选框对象列表, 单选变量)；失败时返回 None。
    """
    try:
        if isinstance(选项列表, (str, bytes)) or not 选项列表:
            return None
        初始值 = "" if 默认值 is None else str(默认值)
        单选变量 = tk.StringVar(value=初始值)
        单选框列表: List[tk.Radiobutton] = []
        for 选项 in 选项列表:
            文本, 值 = _整理选项(选项)
            单选框 = tk.Radiobutton(父容器, text=文本, value=值, variable=单选变量)
            if 是否自动布局:
                单选框.pack(padx=5, pady=5, anchor="w")
            单选框列表.append(单选框)
        return 单选框列表, 单选变量
    except Exception:
        return None


def _整理选项(选项: Any) -> Tuple[str, str]:
    if isinstance(选项, dict):
        文本 = 选项.get("文本", 选项.get("text", 选项.get("名称", "")))
        值 = 选项.get("值", 选项.get("value", 文本))
        return str(文本), str(值)
    if isinstance(选项, (tuple, list)) and len(选项) >= 2:
        return str(选项[0]), str(选项[1])
    return str(选项), str(选项)


if __name__ == "__main__":
    from zfx.窗口 import 单选框 as 单选框模块, 父窗口 as 父窗口模块

    # ===== 示例1：添加一组选项 =====
    窗口 = 父窗口模块.创建()
    print("结果:", 单选框模块.添加多个(窗口, ["男", "女"]) is not None)
    窗口.destroy()

    # ===== 示例2：添加默认选中值 =====
    窗口 = 父窗口模块.创建()
    控件列表, 变量 = 单选框模块.添加多个(窗口, ["普通", "高级"], 默认值="高级")
    print("选中值:", 单选框模块.取选中值(变量))
    窗口.destroy()

    # ===== 示例3：显示文字和实际值分开 =====
    窗口 = 父窗口模块.创建()
    控件列表, 变量 = 单选框模块.添加多个(窗口, [("微信支付", "wechat"), ("支付宝", "alipay")], 默认值="wechat")
    print("选中值:", 单选框模块.取选中值(变量))
    窗口.destroy()

    # ===== 示例4：边界情况，空列表返回 None =====
    窗口 = 父窗口模块.创建()
    print("结果:", 单选框模块.添加多个(窗口, []))
    窗口.destroy()

    # ===== 示例5：异常情况，父容器无效返回 None =====
    print("结果:", 单选框模块.添加多个(None, ["A", "B"]))

    # ===== 示例6：应用场景-选择程序运行模式 =====
    窗口 = 父窗口模块.创建("模式选择")
    控件列表, 变量 = 单选框模块.添加多个(窗口, [("快速模式", "fast"), ("稳定模式", "safe")], 默认值="safe")
    print("当前模式:", 单选框模块.取选中值(变量))
    窗口.destroy()

