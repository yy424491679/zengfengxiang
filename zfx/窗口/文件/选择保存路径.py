from __future__ import annotations

from tkinter import filedialog
from typing import Optional, Sequence, Tuple


文件类型类型 = Optional[Sequence[Tuple[str, str]]]


def 选择保存路径(
    标题: str = "选择保存路径",
    初始目录: Optional[str] = None,
    默认文件名: Optional[str] = None,
    默认后缀: Optional[str] = None,
    文件类型: 文件类型类型 = None,
) -> str:
    """打开保存文件窗口。

    功能说明:
        打开保存文件窗口，让用户选择一个文件保存路径，但不会真的创建或写入文件。

    Args:
        标题 (str): 保存窗口标题。 默认值为 '选择保存路径'。
        初始目录 (str | None): 打开时默认显示的目录。
        默认文件名 (str | None): 保存窗口里默认显示的文件名。
        默认后缀 (str | None): 用户没有填写后缀时自动补上的后缀，例如 ".txt"。 默认值为 None。
        文件类型 (Sequence[tuple[str, str]] | None): 文件类型过滤规则，例如 [("文本文件", "*.txt"), ("所有文件", "*.*")]。 默认值为 None。

    Returns:
        str: 成功时返回保存路径。取消选择或失败时返回空字符串 ""。
    """
    try:
        参数 = {"title": str(标题)}
        if 初始目录:
            参数["initialdir"] = 初始目录
        if 默认文件名:
            参数["initialfile"] = 默认文件名
        if 默认后缀:
            参数["defaultextension"] = 默认后缀
        if 文件类型:
            参数["filetypes"] = 文件类型
        return filedialog.asksaveasfilename(**参数)
    except Exception:
        return ""


if __name__ == "__main__":
    from zfx.窗口 import 文件 as 文件模块

    # ===== 示例1：选择任意保存路径 =====
    print("结果:", 文件模块.选择保存路径())

    # ===== 示例2：指定默认文件名 =====
    print("结果:", 文件模块.选择保存路径("保存结果", 默认文件名="结果.txt"))

    # ===== 示例3：指定默认后缀 =====
    print("结果:", 文件模块.选择保存路径("保存文本", 默认后缀=".txt"))

    # ===== 示例4：指定文件类型过滤 =====
    print("结果:", 文件模块.选择保存路径("保存CSV", 默认后缀=".csv", 文件类型=[("CSV文件", "*.csv"), ("所有文件", "*.*")]))

    # ===== 示例5：取消选择会返回空字符串 =====
    print("结果:", 文件模块.选择保存路径("可以点击取消测试"))

    # ===== 示例6：应用场景-选择程序处理结果的保存位置 =====
    保存路径 = 文件模块.选择保存路径("请选择结果保存位置", 默认文件名="处理结果.txt", 默认后缀=".txt")
    print("准备保存到:", 保存路径)
