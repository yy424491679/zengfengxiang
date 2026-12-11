from __future__ import annotations

from pathlib import Path

# 按文件运行下方示例时，也能找到同分类的函数。
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    __package__ = "zfx.窗口.目录"

from .选择 import 选择


def 选择桌面目录(标题: str = "从桌面选择目录", 是否必须存在: bool | None = None) -> str:
    """打开目录选择窗口。

    功能说明:
        打开目录选择窗口，并默认从当前用户的桌面开始选择，适合用户习惯把文件放在桌面的场景。

    Args:
        标题 (str): 目录选择窗口标题。 默认值为 '从桌面选择目录'。
        是否必须存在 (bool | None): True 表示只能选已有目录，False 表示通常可以新建目录，None 表示使用系统默认行为。

    Returns:
        str: 成功时返回目录路径。取消选择或失败时返回空字符串 ""。
    """
    初始目录 = Path.home() / "Desktop"
    if not 初始目录.exists():
        初始目录 = Path.home()
    return 选择(标题, 初始目录=str(初始目录), 是否必须存在=是否必须存在)


if __name__ == "__main__":
    from zfx.窗口 import 目录 as 目录模块

    # ===== 示例1：从桌面开始选择目录 =====
    print("结果:", 目录模块.选择桌面目录())

    # ===== 示例2：指定窗口标题 =====
    print("结果:", 目录模块.选择桌面目录("请选择桌面上的项目目录"))

    # ===== 示例3：要求目录必须存在 =====
    print("结果:", 目录模块.选择桌面目录("请选择已有目录", 是否必须存在=True))

    # ===== 示例4：允许在目录窗口里新建目录 =====
    print("结果:", 目录模块.选择桌面目录("请选择或新建目录", 是否必须存在=False))

    # ===== 示例5：标题传数字也会转成文本 =====
    print("结果:", 目录模块.选择桌面目录(123))

    # ===== 示例6：应用场景-从桌面选择临时素材目录 =====
    素材目录 = 目录模块.选择桌面目录("请选择桌面上的素材文件夹")
    if 素材目录:
        print("准备处理素材:", 素材目录)

