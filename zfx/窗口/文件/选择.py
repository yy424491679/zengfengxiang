from __future__ import annotations

from tkinter import filedialog
from typing import Optional, Sequence, Tuple


文件类型类型 = Optional[Sequence[Tuple[str, str]]]


def 选择(
    标题: str = "选择文件",
    初始目录: Optional[str] = None,
    文件类型: 文件类型类型 = None,
) -> str:
    """打开文件选择窗口，并返回用户选择的文件路径。

    功能说明:
        这个函数用于让用户从电脑中选择一个文件。
        用户选择文件后，返回该文件的完整路径。
        用户取消选择或发生异常时返回空字符串。
        常用于选择 txt、csv、xlsx、图片等需要处理的文件。

    Args:
        标题 (str): 文件选择窗口标题。 默认值为 '选择文件'。
        初始目录 (str | None): 打开时默认显示的目录。
        文件类型 (Sequence[tuple[str, str]] | None): 文件类型过滤规则，例如 [("文本文件", "*.txt"), ("所有文件", "*.*")]。 默认值为 None。

    Returns:
        str: 成功时返回文件路径。取消或失败时返回空字符串 ""。
    """
    try:
        参数 = {"title": str(标题)}
        if 初始目录:
            参数["initialdir"] = 初始目录
        if 文件类型:
            参数["filetypes"] = 文件类型
        return filedialog.askopenfilename(**参数)
    except Exception:
        return ""


if __name__ == "__main__":
    from zfx.窗口 import 下拉框 as 下拉框模块, 信息框 as 信息框模块, 列表框 as 列表框模块, 复选框 as 复选框模块, 多行文本框 as 多行文本框模块, 子窗口 as 子窗口模块, 按钮 as 按钮模块, 控件 as 控件模块, 文件 as 文件模块, 标签 as 标签模块, 父窗口 as 父窗口模块, 目录 as 目录模块, 输入框 as 输入框模块
    print("===== 示例1：选择任意文件 =====")
    print("结果:", 文件模块.选择())

    print("\n===== 示例2：选择文本文件 =====")
    print("结果:", 文件模块.选择("选择文本文件", 文件类型=[("文本文件", "*.txt"), ("所有文件", "*.*")]))

    print("\n===== 示例3：选择 CSV 文件 =====")
    print("结果:", 文件模块.选择("选择CSV", 文件类型=[("CSV文件", "*.csv"), ("所有文件", "*.*")]))

    print("\n===== 示例4：指定初始目录 =====")
    print("结果:", 文件模块.选择("从桌面选择", 初始目录="C:\\Users\\Administrator\\Desktop"))

    print("\n===== 示例5：取消选择会返回空字符串 =====")
    print("结果:", 文件模块.选择("可以点击取消测试"))

    print("\n===== 示例6：应用场景-选择要处理的数据文件 =====")
    文件路径 = 文件模块.选择("请选择要处理的数据文件", 文件类型=[("常见数据", "*.txt;*.csv"), ("所有文件", "*.*")])
    print("选择结果:", 文件路径)
