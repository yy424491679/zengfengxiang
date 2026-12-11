from __future__ import annotations

from typing import Any, Optional
import tkinter as tk


def 添加(
    父容器: Any,
    默认内容: str = "",
    *,
    宽度: int = 30,
    是否密码框: bool = False,
    字体大小: int = 12,
    字体名称: str = "Microsoft YaHei",
    文字颜色: Optional[str] = None,
    背景颜色: Optional[str] = None,
    对齐方式: Optional[str] = None,
    是否自动布局: bool = True,
) -> Optional[tk.Entry]:
    """在窗口或容器中添加单行输入框。

    功能说明:
        这个函数用于添加一个单行文本输入框。
        用户可以在输入框中输入账号、关键词、路径等内容。
        是否密码框=True 时，输入内容会以星号显示。
        创建失败时返回 None。

    Args:
        父容器 (tk.Misc): 输入框要放到哪个窗口或容器里。
        默认内容 (str): 输入框初始内容。 默认值为 ''。
        宽度 (int): 输入框宽度，默认 30。
        是否密码框 (bool): 是否按密码形式显示，默认 False。
        字体大小 (int): 字体大小，默认 12。
        字体名称 (str): 字体名称，默认 Microsoft YaHei。
        文字颜色 (str | None): 文字颜色，例如 "red"。 默认值为 None。
        背景颜色 (str | None): 背景颜色。 默认值为 None。
        对齐方式 (str | None): 内容对齐方式，可写 "left"、"center"、"right"。 默认值为 None。
        是否自动布局 (bool): 是否创建后自动显示，默认 True。

    Returns:
        tk.Entry | None: 成功时返回输入框控件对象。失败时返回 None。
    """
    try:
        参数 = {
            "width": int(宽度),
            "show": "*" if 是否密码框 else "",
            "font": (字体名称, int(字体大小)),
        }
        if 文字颜色 is not None:
            参数["fg"] = 文字颜色
        if 背景颜色 is not None:
            参数["bg"] = 背景颜色
        if 对齐方式 is not None:
            参数["justify"] = str(对齐方式)
        输入框 = tk.Entry(父容器, **参数)
        if 默认内容:
            输入框.insert(0, str(默认内容))
        if 是否自动布局:
            输入框.pack(padx=5, pady=5)
        return 输入框
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 下拉框 as 下拉框模块, 信息框 as 信息框模块, 列表框 as 列表框模块, 复选框 as 复选框模块, 多行文本框 as 多行文本框模块, 子窗口 as 子窗口模块, 按钮 as 按钮模块, 控件 as 控件模块, 文件 as 文件模块, 标签 as 标签模块, 父窗口 as 父窗口模块, 目录 as 目录模块, 输入框 as 输入框模块
    print("===== 示例1：添加普通输入框 =====")
    窗口 = 父窗口模块.创建("示例", "300x180")
    print("结果:", 输入框模块.添加(窗口) is not None)
    窗口.destroy()

    print("\n===== 示例2：添加带默认内容的输入框 =====")
    窗口 = 父窗口模块.创建("示例", "300x180")
    print("结果:", 输入框模块.添加(窗口, "默认内容") is not None)
    窗口.destroy()

    print("\n===== 示例3：添加密码输入框 =====")
    窗口 = 父窗口模块.创建("示例", "300x180")
    print("结果:", 输入框模块.添加(窗口, 是否密码框=True) is not None)
    窗口.destroy()

    print("\n===== 示例4：设置输入框宽度 =====")
    窗口 = 父窗口模块.创建("示例", "300x180")
    print("结果:", 输入框模块.添加(窗口, 宽度=50) is not None)
    窗口.destroy()

    print("\n===== 示例5：父容器无效 =====")
    print("结果:", 输入框模块.添加(object()))

    print("\n===== 示例6：应用场景-添加账号输入框 =====")
    窗口 = 父窗口模块.创建("登录", "320x200")
    print("结果:", 输入框模块.添加(窗口, "请输入账号") is not None)
    窗口.destroy()
