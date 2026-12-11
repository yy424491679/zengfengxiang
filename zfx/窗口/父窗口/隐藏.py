from __future__ import annotations

from typing import Any


def 隐藏(窗口对象: Any) -> bool:
    """隐藏父窗口。

    功能说明:
        这个函数用于临时隐藏父窗口。
        隐藏后窗口不会显示在屏幕上，但窗口对象还存在。
        可以用 父窗口.显示() 或 父窗口.还原() 再显示出来。
        隐藏成功返回 True，失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        bool: 隐藏成功返回 True。失败时返回 False。
    """
    try:
        窗口对象.withdraw()
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：隐藏普通窗口 =====")
    窗口 = 父窗口模块.创建("普通窗口", "400x300")
    print("结果:", 父窗口模块.隐藏(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：全屏后隐藏 =====")
    窗口 = 父窗口模块.创建("全屏窗口", "400x300")
    父窗口模块.全屏(窗口)
    print("结果:", 父窗口模块.隐藏(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：最小化后隐藏 =====")
    窗口 = 父窗口模块.创建("最小化窗口", "400x300")
    父窗口模块.最小化(窗口)
    print("结果:", 父窗口模块.隐藏(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，重复隐藏通常也会返回 True =====")
    窗口 = 父窗口模块.创建("重复隐藏", "400x300")
    父窗口模块.隐藏(窗口)
    print("结果:", 父窗口模块.隐藏(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.隐藏(None))

    print("\n===== 示例6：应用场景-启动后先隐藏主窗口 =====")
    窗口 = 父窗口模块.创建("后台工具", "420x260")
    后台模式 = True
    if 后台模式:
        print("隐藏结果:", 父窗口模块.隐藏(窗口))
    if 窗口:
        窗口.destroy()
