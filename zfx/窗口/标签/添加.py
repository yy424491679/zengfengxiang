from __future__ import annotations

from typing import Any, Optional
import tkinter as tk


def 添加(
    父容器: Any,
    文本: str = "",
    *,
    字体大小: int = 12,
    字体名称: str = "Microsoft YaHei",
    文字颜色: Optional[str] = None,
    背景颜色: Optional[str] = None,
    宽度: Optional[int] = None,
    高度: Optional[int] = None,
    对齐方式: Optional[str] = None,
    自动换行宽度: Optional[int] = None,
    是否自动布局: bool = True,
) -> Optional[tk.Label]:
    """在窗口或容器中添加一段文字标签。

    功能说明:
        这个函数用于在界面上显示普通文字。
        常用于显示标题、说明、状态提示、字段名称。
        默认会自动使用 pack() 布局显示。
        创建失败时返回 None。

    Args:
        父容器 (tk.Misc): 标签要放到哪个窗口或容器里。
        文本 (str): 标签显示的文字。 默认值为 ''。
        字体大小 (int): 字体大小，默认 12。
        字体名称 (str): 字体名称，默认 Microsoft YaHei。
        文字颜色 (str | None): 文字颜色，例如 "red"。 默认值为 None。
        背景颜色 (str | None): 背景颜色。 默认值为 None。
        宽度 (int | None): 标签宽度，单位大致按字符数量计算。 默认值为 None。
        高度 (int | None): 标签高度，单位大致按文本行数计算。 默认值为 None。
        对齐方式 (str | None): 多行文字对齐方式，可写 "left"、"center"、"right"。 默认值为 None。
        自动换行宽度 (int | None): 文字自动换行宽度，单位是像素。 默认值为 None。
        是否自动布局 (bool): 是否创建后自动显示，默认 True。

    Returns:
        tk.Label | None: 成功时返回标签控件对象。失败时返回 None。
    """
    try:
        参数 = {"text": str(文本), "font": (字体名称, 字体大小)}
        if 文字颜色 is not None:
            参数["fg"] = 文字颜色
        if 背景颜色 is not None:
            参数["bg"] = 背景颜色
        if 宽度 is not None:
            参数["width"] = int(宽度)
        if 高度 is not None:
            参数["height"] = int(高度)
        if 对齐方式 is not None:
            参数["justify"] = str(对齐方式)
        if 自动换行宽度 is not None:
            参数["wraplength"] = int(自动换行宽度)
        标签 = tk.Label(父容器, **参数)
        if 是否自动布局:
            标签.pack(padx=5, pady=5)
        return 标签
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 下拉框 as 下拉框模块, 信息框 as 信息框模块, 列表框 as 列表框模块, 复选框 as 复选框模块, 多行文本框 as 多行文本框模块, 子窗口 as 子窗口模块, 按钮 as 按钮模块, 控件 as 控件模块, 文件 as 文件模块, 标签 as 标签模块, 父窗口 as 父窗口模块, 目录 as 目录模块, 输入框 as 输入框模块
    print("===== 示例1：添加普通标签 =====")
    窗口 = 父窗口模块.创建("示例", "300x180")
    print("结果:", 标签模块.添加(窗口, "你好") is not None)
    窗口.destroy()

    print("\n===== 示例2：添加大字体标签 =====")
    窗口 = 父窗口模块.创建("示例", "300x180")
    print("结果:", 标签模块.添加(窗口, "标题", 字体大小=18) is not None)
    窗口.destroy()

    print("\n===== 示例3：设置文字颜色 =====")
    窗口 = 父窗口模块.创建("示例", "300x180")
    print("结果:", 标签模块.添加(窗口, "红色文字", 文字颜色="red") is not None)
    窗口.destroy()

    print("\n===== 示例4：不自动布局 =====")
    窗口 = 父窗口模块.创建("示例", "300x180")
    标签 = 标签模块.添加(窗口, "稍后布局", 是否自动布局=False)
    print("结果:", 标签 is not None)
    窗口.destroy()

    print("\n===== 示例5：父容器无效 =====")
    print("结果:", 标签模块.添加(object(), "文字"))

    print("\n===== 示例6：应用场景-添加表单说明文字 =====")
    窗口 = 父窗口模块.创建("登录", "320x200")
    print("结果:", 标签模块.添加(窗口, "请输入账号和密码") is not None)
    窗口.destroy()
