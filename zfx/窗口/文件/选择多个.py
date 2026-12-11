from __future__ import annotations

from tkinter import filedialog
from typing import List, Optional, Sequence, Tuple


文件类型类型 = Optional[Sequence[Tuple[str, str]]]


def 选择多个(
    标题: str = "选择多个文件",
    初始目录: Optional[str] = None,
    文件类型: 文件类型类型 = None,
) -> List[str]:
    """打开文件选择窗口。

    功能说明:
        打开文件选择窗口，让用户一次选择多个文件，并返回文件路径列表。

    Args:
        标题 (str): 文件选择窗口标题。 默认值为 '选择多个文件'。
        初始目录 (str | None): 打开时默认显示的目录。
        文件类型 (Sequence[tuple[str, str]] | None): 文件类型过滤规则，例如 [("文本文件", "*.txt"), ("所有文件", "*.*")]。 默认值为 None。

    Returns:
        list[str]: 成功时返回文件路径列表。取消选择或失败时返回空列表 []。
    """
    try:
        参数 = {"title": str(标题)}
        if 初始目录:
            参数["initialdir"] = 初始目录
        if 文件类型:
            参数["filetypes"] = 文件类型
        return list(filedialog.askopenfilenames(**参数))
    except Exception:
        return []


if __name__ == "__main__":
    from zfx.窗口 import 文件 as 文件模块

    # ===== 示例1：选择多个任意文件 =====
    print("结果:", 文件模块.选择多个())

    # ===== 示例2：选择多个文本文件 =====
    print("结果:", 文件模块.选择多个("选择文本文件", 文件类型=[("文本文件", "*.txt"), ("所有文件", "*.*")]))

    # ===== 示例3：选择多个图片文件 =====
    print("结果:", 文件模块.选择多个("选择图片", 文件类型=[("图片文件", "*.png;*.jpg;*.jpeg"), ("所有文件", "*.*")]))

    # ===== 示例4：指定初始目录 =====
    print("结果:", 文件模块.选择多个("从桌面选择", 初始目录=r"C:\Users\Administrator\Desktop"))

    # ===== 示例5：取消选择会返回空列表 =====
    print("结果:", 文件模块.选择多个("可以点击取消测试"))

    # ===== 示例6：应用场景-批量选择待处理数据文件 =====
    文件列表 = 文件模块.选择多个("请选择要批量处理的数据", 文件类型=[("数据文件", "*.txt;*.csv"), ("所有文件", "*.*")])
    for 文件路径 in 文件列表:
        print("待处理:", 文件路径)
