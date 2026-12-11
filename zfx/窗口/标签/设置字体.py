from __future__ import annotations

from typing import Any


def 设置字体(标签对象: Any, 字体名称: str = "Microsoft YaHei", 字号: int = 12, *, 是否加粗: bool = False, 是否斜体: bool = False) -> bool:
    """设置标签文字字体。

    功能说明:
        设置标签文字字体，适合制作标题、说明文字、重点提示。

    Args:
        标签对象 (tk.Label): 由 标签.添加() 创建出来的标签对象。
        字体名称 (str): 字体名称，例如 "Microsoft YaHei"、"宋体"、"Arial"。 默认值为 'Microsoft YaHei'。
        字号 (int): 字体大小，必须大于 0。 默认值为 12。
        是否加粗 (bool): True 表示文字加粗。 默认值为 False。
        是否斜体 (bool): True 表示文字斜体。 默认值为 False。

    Returns:
        bool: 设置成功返回 True，失败返回 False。
    """
    try:
        字号 = int(字号)
        if 字号 <= 0:
            return False
        样式 = []
        if 是否加粗:
            样式.append("bold")
        if 是否斜体:
            样式.append("italic")
        字体 = (str(字体名称), 字号, " ".join(样式)) if 样式 else (str(字体名称), 字号)
        标签对象.configure(font=字体)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 标签 as 标签模块, 父窗口 as 父窗口模块

    # ===== 示例1：设置普通字体 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    标签 = 标签模块.添加(窗口, "提示")
    print("结果:", 标签模块.设置字体(标签, "Microsoft YaHei", 12))
    窗口.destroy()

    # ===== 示例2：设置大字号标题 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    标签 = 标签模块.添加(窗口, "标题")
    print("结果:", 标签模块.设置字体(标签, "Microsoft YaHei", 18))
    窗口.destroy()

    # ===== 示例3：设置加粗字体 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    标签 = 标签模块.添加(窗口, "重点")
    print("结果:", 标签模块.设置字体(标签, "Microsoft YaHei", 14, 是否加粗=True))
    窗口.destroy()

    # ===== 示例4：边界情况，字号小于等于 0 返回 False =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    标签 = 标签模块.添加(窗口, "提示")
    print("结果:", 标签模块.设置字体(标签, "Microsoft YaHei", 0))
    窗口.destroy()

    # ===== 示例5：异常情况，标签对象无效返回 False =====
    print("结果:", 标签模块.设置字体(None, "Microsoft YaHei", 12))

    # ===== 示例6：应用场景-设置页面标题字体 =====
    窗口 = 父窗口模块.创建("工具", "320x220")
    标题 = 标签模块.添加(窗口, "任务工具")
    标签模块.设置字体(标题, "Microsoft YaHei", 18, 是否加粗=True)
    print("字体:", 标签模块.取字体(标题))
    窗口.destroy()
