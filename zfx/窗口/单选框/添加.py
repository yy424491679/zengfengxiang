from __future__ import annotations

from typing import Any, Optional, Tuple
import tkinter as tk


def 添加(
    父容器: Any,
    文本: str = "选项",
    值: Any = None,
    单选变量: Any = None,
    *,
    是否选中: bool = False,
    是否自动布局: bool = True,
) -> Optional[Tuple[tk.Radiobutton, Any]]:
    """在窗口或容器中添加单选框。

    功能说明:
        这个函数用于添加一个单选框，也就是多个选项中只能选一个的控件。
        多个单选框想组成一组选项时，要共用同一个单选变量。
        返回值包含单选框控件和单选变量，也就是 (单选框对象, 单选变量)。
        如果只是想快速添加一组选项，新手更建议使用 单选框.添加多个()。
        创建失败时返回 None。

    Args:
        父容器 (tk.Misc): 单选框要放到哪个窗口或容器里。
        文本 (str): 单选框旁边显示的文字。 默认值为 '选项'。
        值 (Any): 选中这个单选框后保存到变量里的值，默认使用 文本。
        单选变量 (tk.Variable | tuple | list | None): 同一组选项共用的变量，可以传 添加() 返回的第二个值。 默认值为 None。
        是否选中 (bool): 初始是否选中这个单选框，默认 False。
        是否自动布局 (bool): 是否创建后自动显示，默认 True。

    Returns:
        tuple[tk.Radiobutton, Any] | None: 成功时返回 (单选框对象, 单选变量)。失败时返回 None。
    """
    try:
        if 值 is None:
            值 = 文本
        if isinstance(单选变量, (tuple, list)) and len(单选变量) >= 2:
            单选变量 = 单选变量[1]
        if 单选变量 is None:
            单选变量 = tk.StringVar(value="")
        单选框 = tk.Radiobutton(父容器, text=str(文本), value=str(值), variable=单选变量)
        if 是否选中:
            单选变量.set(str(值))
        if 是否自动布局:
            单选框.pack(padx=5, pady=5, anchor="w")
        return 单选框, 单选变量
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 单选框 as 单选框模块, 父窗口 as 父窗口模块

    print("===== 示例1：添加一个单选框 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 单选框模块.添加(窗口, "男") is not None)
    窗口.destroy()

    print("\n===== 示例2：添加默认选中的单选框 =====")
    窗口 = 父窗口模块.创建()
    控件, 变量 = 单选框模块.添加(窗口, "女", 是否选中=True)
    print("选中值:", 单选框模块.取选中值(变量))
    窗口.destroy()

    print("\n===== 示例3：多个单选框共用同一个变量 =====")
    窗口 = 父窗口模块.创建()
    控件1, 变量 = 单选框模块.添加(窗口, "小", "small")
    控件2, 变量 = 单选框模块.添加(窗口, "大", "large", 变量, 是否选中=True)
    print("选中值:", 单选框模块.取选中值(变量))
    窗口.destroy()

    print("\n===== 示例4：不自动布局，后面自己布局 =====")
    窗口 = 父窗口模块.创建()
    结果 = 单选框模块.添加(窗口, "稍后布局", 是否自动布局=False)
    print("结果:", 结果 is not None)
    窗口.destroy()

    print("\n===== 示例5：父容器无效 =====")
    print("结果:", 单选框模块.添加(None, "选项"))

    print("\n===== 示例6：应用场景-添加支付方式选项 =====")
    窗口 = 父窗口模块.创建("支付方式")
    控件1, 变量 = 单选框模块.添加(窗口, "微信", "wechat")
    控件2, 变量 = 单选框模块.添加(窗口, "支付宝", "alipay", 变量, 是否选中=True)
    print("当前支付方式:", 单选框模块.取选中值(变量))
    窗口.destroy()

