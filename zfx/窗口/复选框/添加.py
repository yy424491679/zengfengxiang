from __future__ import annotations

from typing import Any, Optional, Tuple
import tkinter as tk


def 添加(
    父容器: Any,
    文本: str = "选项",
    *,
    是否选中: bool = False,
    是否自动布局: bool = True,
) -> Optional[Tuple[tk.Checkbutton, tk.BooleanVar]]:
    """在窗口或容器中添加复选框。

    功能说明:
        这个函数用于添加可以勾选或取消勾选的选项。
        常用于“记住密码”“启用代理”“是否覆盖”等开关选项。
        返回值包含复选框控件和状态变量，也就是 (复选框对象, 状态变量)。
        创建失败时返回 None。

    Args:
        父容器 (tk.Misc): 复选框要放到哪个窗口或容器里。
        文本 (str): 复选框旁边显示的文字。 默认值为 '选项'。
        是否选中 (bool): 初始是否勾选，默认 False。
        是否自动布局 (bool): 是否创建后自动显示，默认 True。

    Returns:
        tuple[tk.Checkbutton, tk.BooleanVar] | None: 成功时返回 (复选框对象, 状态变量)。失败时返回 None。
    """
    try:
        变量 = tk.BooleanVar(value=bool(是否选中))
        复选框 = tk.Checkbutton(父容器, text=str(文本), variable=变量)
        if 是否自动布局:
            复选框.pack(padx=5, pady=5)
        return 复选框, 变量
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 下拉框 as 下拉框模块, 信息框 as 信息框模块, 列表框 as 列表框模块, 复选框 as 复选框模块, 多行文本框 as 多行文本框模块, 子窗口 as 子窗口模块, 按钮 as 按钮模块, 控件 as 控件模块, 文件 as 文件模块, 标签 as 标签模块, 父窗口 as 父窗口模块, 目录 as 目录模块, 输入框 as 输入框模块
    print("===== 示例1：添加未选中复选框 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 复选框模块.添加(窗口, "启用") is not None)
    窗口.destroy()

    print("\n===== 示例2：添加默认选中的复选框 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 复选框模块.添加(窗口, "记住密码", 是否选中=True) is not None)
    窗口.destroy()

    print("\n===== 示例3：不自动布局 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 复选框模块.添加(窗口, "稍后布局", 是否自动布局=False) is not None)
    窗口.destroy()

    print("\n===== 示例4：文本传数字也会转文本 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 复选框模块.添加(窗口, 123) is not None)
    窗口.destroy()

    print("\n===== 示例5：父容器无效 =====")
    print("结果:", 复选框模块.添加(None, "选项"))

    print("\n===== 示例6：应用场景-添加是否覆盖文件选项 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 复选框模块.添加(窗口, "覆盖已有文件") is not None)
    窗口.destroy()
