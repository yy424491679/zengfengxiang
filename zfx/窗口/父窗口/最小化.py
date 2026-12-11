from __future__ import annotations

from typing import Any


def 最小化(窗口对象: Any) -> bool:
    """把父窗口最小化到任务栏。

    功能说明:
        这个函数用于把父窗口最小化。
        常用于任务在后台运行时，临时把窗口收起来。
        最小化后可以再用 父窗口.还原() 或 父窗口.显示() 恢复。
        最小化成功返回 True，失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        bool: 最小化成功返回 True。失败时返回 False。
    """
    try:
        窗口对象.iconify()
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：最小化普通窗口 =====")
    窗口 = 父窗口模块.创建("普通窗口", "400x300")
    print("结果:", 父窗口模块.最小化(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：最大化后再最小化 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    父窗口模块.最大化(窗口)
    print("结果:", 父窗口模块.最小化(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：最小化固定大小窗口 =====")
    窗口 = 父窗口模块.创建("固定窗口", "400x300", 是否允许调整大小=False)
    print("结果:", 父窗口模块.最小化(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，重复最小化通常也会返回 True =====")
    窗口 = 父窗口模块.创建("重复最小化", "400x300")
    父窗口模块.最小化(窗口)
    print("结果:", 父窗口模块.最小化(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.最小化(None))

    print("\n===== 示例6：应用场景-任务开始后自动最小化 =====")
    窗口 = 父窗口模块.创建("后台任务", "420x260")
    任务已开始 = True
    if 任务已开始:
        print("最小化结果:", 父窗口模块.最小化(窗口))
    if 窗口:
        窗口.destroy()
