from __future__ import annotations

from typing import Any, Optional
import tkinter as tk


def 添加(
    父容器: Any,
    默认内容: str = "",
    *,
    宽度: int = 50,
    高度: int = 10,
    是否自动布局: bool = True,
) -> Optional[tk.Text]:
    """在窗口或容器中添加多行文本框。

    功能说明:
        这个函数用于添加可以输入多行内容的文本框。
        常用于显示日志、编辑大段文本、输入备注等场景。
        默认会自动使用 pack() 布局显示。
        创建失败时返回 None。

    Args:
        父容器 (tk.Misc): 多行文本框要放到哪个窗口或容器里。
        默认内容 (str): 初始显示内容。 默认值为 ''。
        宽度 (int): 文本框宽度，默认 50。
        高度 (int): 文本框高度，默认 10。
        是否自动布局 (bool): 是否创建后自动显示，默认 True。

    Returns:
        tk.Text | None: 成功时返回多行文本框控件对象。失败时返回 None。
    """
    try:
        文本框 = tk.Text(父容器, width=宽度, height=高度)
        if 默认内容:
            文本框.insert("1.0", str(默认内容))
        if 是否自动布局:
            文本框.pack(padx=5, pady=5)
        return 文本框
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 下拉框 as 下拉框模块, 信息框 as 信息框模块, 列表框 as 列表框模块, 复选框 as 复选框模块, 多行文本框 as 多行文本框模块, 子窗口 as 子窗口模块, 按钮 as 按钮模块, 控件 as 控件模块, 文件 as 文件模块, 标签 as 标签模块, 父窗口 as 父窗口模块, 目录 as 目录模块, 输入框 as 输入框模块
    print("===== 示例1：添加普通多行文本框 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 多行文本框模块.添加(窗口) is not None)
    窗口.destroy()

    print("\n===== 示例2：添加默认内容 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 多行文本框模块.添加(窗口, "第一行\n第二行") is not None)
    窗口.destroy()

    print("\n===== 示例3：设置宽高 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 多行文本框模块.添加(窗口, 宽度=80, 高度=20) is not None)
    窗口.destroy()

    print("\n===== 示例4：不自动布局 =====")
    窗口 = 父窗口模块.创建()
    控件 = 多行文本框模块.添加(窗口, 是否自动布局=False)
    print("结果:", 控件 is not None)
    窗口.destroy()

    print("\n===== 示例5：父容器无效 =====")
    print("结果:", 多行文本框模块.添加(object()))

    print("\n===== 示例6：应用场景-添加日志显示区域 =====")
    窗口 = 父窗口模块.创建("日志", "500x320")
    print("结果:", 多行文本框模块.添加(窗口, "运行日志...\n", 高度=12) is not None)
    窗口.destroy()
