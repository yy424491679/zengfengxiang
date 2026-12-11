from __future__ import annotations

from typing import Optional

# 按文件运行下方示例时，也能找到同分类的函数。
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    __package__ = "zfx.窗口.目录"

from .选择可新建目录 import 选择可新建目录


def 选择输出目录(标题: str = "选择输出目录", 初始目录: Optional[str] = None) -> str:
    """打开目录选择窗口。

    功能说明:
        打开目录选择窗口，让用户选择程序输出结果要保存到哪个文件夹，适合导出、下载、批量生成文件。

    Args:
        标题 (str): 目录选择窗口标题。 默认值为 '选择输出目录'。
        初始目录 (str | None): 打开时默认显示的目录。

    Returns:
        str: 成功时返回输出目录路径。取消选择或失败时返回空字符串 ""。
    """
    return 选择可新建目录(标题, 初始目录=初始目录)


if __name__ == "__main__":
    from zfx.窗口 import 目录 as 目录模块

    # ===== 示例1：选择输出目录 =====
    print("结果:", 目录模块.选择输出目录())

    # ===== 示例2：指定窗口标题 =====
    print("结果:", 目录模块.选择输出目录("请选择报表输出目录"))

    # ===== 示例3：指定初始目录 =====
    print("结果:", 目录模块.选择输出目录("从桌面选择输出目录", 初始目录=r"C:\Users\Administrator\Desktop"))

    # ===== 示例4：取消选择会返回空字符串 =====
    print("结果:", 目录模块.选择输出目录("可以点击取消测试"))

    # ===== 示例5：标题传数字也会转成文本 =====
    print("结果:", 目录模块.选择输出目录(123))

    # ===== 示例6：应用场景-批量处理图片后选择保存目录 =====
    输出目录 = 目录模块.选择输出目录("请选择处理后图片保存目录")
    if 输出目录:
        print("图片将保存到:", 输出目录)

