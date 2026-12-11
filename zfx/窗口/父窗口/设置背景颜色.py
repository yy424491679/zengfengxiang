from __future__ import annotations

from typing import Any


def 设置背景颜色(窗口对象: Any, 颜色: str) -> bool:
    """设置父窗口背景颜色。

    功能说明:
        这个函数用于修改父窗口的背景颜色。
        颜色可以传入常见英文颜色，例如 "white"、"red"、"lightblue"。
        颜色也可以传入十六进制颜色，例如 "#f5f5f5"。
        设置成功返回 True，设置失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。
        颜色 (str): 要设置的背景颜色。

    Returns:
        bool: 设置成功返回 True。失败时返回 False。
    """
    try:
        窗口对象.configure(bg=str(颜色))
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：设置白色背景 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置背景颜色(窗口, "white"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：设置浅蓝色背景 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置背景颜色(窗口, "lightblue"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：使用十六进制颜色 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置背景颜色(窗口, "#f5f5f5"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，颜色无效会返回 False =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置背景颜色(窗口, "不是颜色"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.设置背景颜色(None, "white"))

    print("\n===== 示例6：应用场景-根据主题切换背景色 =====")
    主题 = "夜间"
    窗口 = 父窗口模块.创建("主题窗口", "420x260")
    颜色 = "#222222" if 主题 == "夜间" else "white"
    print("切换结果:", 父窗口模块.设置背景颜色(窗口, 颜色))
    if 窗口:
        窗口.destroy()
