from __future__ import annotations

from typing import Any, Optional


def 设置位置(
    控件对象: Any,
    布局方式: str = "pack",
    *,
    行: int = 0,
    列: int = 0,
    X坐标: int = 0,
    Y坐标: int = 0,
    上下间距: int = 5,
    左右间距: int = 5,
    填充: Optional[str] = None,
    是否展开: bool = False,
    对齐方式: Optional[str] = None,
    跨行: int = 1,
    跨列: int = 1,
    宽度: Optional[int] = None,
    高度: Optional[int] = None,
) -> bool:
    """设置按钮、标签、输入框等控件在窗口中的位置。

    功能说明:
        设置按钮、标签、输入框等控件在窗口中的位置，支持 pack、grid、place 三种常用布局方式。

    Args:
        控件对象 (tk.Misc): 要设置位置的控件对象，例如按钮、标签、输入框等。
        布局方式 (str): "pack" 表示按顺序自动排列。
            "grid" 表示按行和列排列。
            "place" 表示按具体坐标摆放。 默认值为 'pack'。
        行 (int): grid 布局时使用，表示放在第几行。 默认值为 0。
        列 (int): grid 布局时使用，表示放在第几列。 默认值为 0。
        X坐标 (int): place 布局时使用，表示距离左边多少像素。 默认值为 0。
        Y坐标 (int): place 布局时使用，表示距离上边多少像素。 默认值为 0。
        上下间距 (int): 控件上下方向的外边距。 默认值为 5。
        左右间距 (int): 控件左右方向的外边距。 默认值为 5。
        填充 (str | None): pack 布局时常用，例如 "x" 表示横向填充，"both" 表示横向和纵向都填充。 默认值为 None。
        是否展开 (bool): pack 布局时使用，True 表示窗口变大时控件可以跟着扩展。 默认值为 False。
        对齐方式 (str | None): pack 布局时可以传 "left"、"right"、"top"、"bottom"。
            grid 布局时可以传 "w"、"e"、"n"、"s"、"we" 等。 默认值为 None。
        跨行 (int): grid 布局时使用，表示控件占用几行。 默认值为 1。
        跨列 (int): grid 布局时使用，表示控件占用几列。 默认值为 1。
        宽度 (int | None): place 布局时可以指定控件宽度。 默认值为 None。
        高度 (int | None): place 布局时可以指定控件高度。 默认值为 None。

    Returns:
        bool: 设置成功返回 True。设置失败返回 False。
    """
    try:
        布局方式 = str(布局方式).lower()

        if 布局方式 == "pack":
            参数 = {
                "padx": 左右间距,
                "pady": 上下间距,
                "expand": 是否展开,
            }
            if 填充 is not None:
                参数["fill"] = 填充
            if 对齐方式 is not None:
                参数["side"] = 对齐方式
            控件对象.pack(**参数)
            return True

        if 布局方式 == "grid":
            参数 = {
                "row": 行,
                "column": 列,
                "padx": 左右间距,
                "pady": 上下间距,
                "rowspan": 跨行,
                "columnspan": 跨列,
            }
            if 对齐方式 is not None:
                参数["sticky"] = 对齐方式
            控件对象.grid(**参数)
            return True

        if 布局方式 == "place":
            参数 = {
                "x": X坐标,
                "y": Y坐标,
            }
            if 宽度 is not None:
                参数["width"] = 宽度
            if 高度 is not None:
                参数["height"] = 高度
            控件对象.place(**参数)
            return True

        return False
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 下拉框 as 下拉框模块, 信息框 as 信息框模块, 列表框 as 列表框模块, 复选框 as 复选框模块, 多行文本框 as 多行文本框模块, 子窗口 as 子窗口模块, 按钮 as 按钮模块, 控件 as 控件模块, 文件 as 文件模块, 标签 as 标签模块, 父窗口 as 父窗口模块, 目录 as 目录模块, 输入框 as 输入框模块
    import tkinter as tk

    # ===== 示例1：基础用法，用 pack 自动排列控件 =====
    窗口1 = 父窗口模块.创建("示例1", "320x200")
    标签1 = tk.Label(窗口1, text="我是一个标签")
    print(控件模块.设置位置(标签1, "pack"))

    # ===== 示例2：用 grid 按行列摆放控件 =====
    窗口2 = 父窗口模块.创建("示例2", "320x200")
    标签2 = tk.Label(窗口2, text="用户名：")
    输入框2 = tk.Entry(窗口2)
    控件模块.设置位置(标签2, "grid", 行=0, 列=0)
    控件模块.设置位置(输入框2, "grid", 行=0, 列=1)

    # ===== 示例3：用 place 按坐标摆放控件 =====
    窗口3 = 父窗口模块.创建("示例3", "320x200")
    按钮3 = tk.Button(窗口3, text="确定")
    控件模块.设置位置(按钮3, "place", X坐标=100, Y坐标=60, 宽度=100, 高度=32)

    # ===== 示例4：边界情况，让控件横向填满窗口 =====
    窗口4 = 父窗口模块.创建("示例4", "320x200")
    标签4 = tk.Label(窗口4, text="横向填充", bg="lightblue")
    控件模块.设置位置(标签4, "pack", 填充="x", 左右间距=0)

    # ===== 示例5：异常情况，布局方式写错会返回 False =====
    窗口5 = 父窗口模块.创建("示例5", "320x200")
    标签5 = tk.Label(窗口5, text="测试")
    print(控件模块.设置位置(标签5, "未知布局"))

    # ===== 示例6：稍复杂场景，制作一个简单登录区 =====
    窗口6 = 父窗口模块.创建("登录", "360x220")
    用户名标签 = tk.Label(窗口6, text="用户名：")
    用户名输入框 = tk.Entry(窗口6)
    密码标签 = tk.Label(窗口6, text="密码：")
    密码输入框 = tk.Entry(窗口6, show="*")
    登录按钮 = tk.Button(窗口6, text="登录")
    控件模块.设置位置(用户名标签, "grid", 行=0, 列=0, 对齐方式="e")
    控件模块.设置位置(用户名输入框, "grid", 行=0, 列=1)
    控件模块.设置位置(密码标签, "grid", 行=1, 列=0, 对齐方式="e")
    控件模块.设置位置(密码输入框, "grid", 行=1, 列=1)
    控件模块.设置位置(登录按钮, "grid", 行=2, 列=0, 跨列=2)
