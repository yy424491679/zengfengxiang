from __future__ import annotations

from typing import Any


def 还原(窗口对象: Any) -> bool:
    """把父窗口从最小化或最大化状态还原为普通窗口。

    功能说明:
        这个函数用于把父窗口恢复成普通显示状态。
        常用于最小化后恢复窗口，或最大化后恢复窗口。
        内部会先显示窗口，再把窗口状态设置为 normal。
        还原成功返回 True，失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        bool: 还原成功返回 True。失败时返回 False。
    """
    try:
        窗口对象.deiconify()
        窗口对象.state("normal")
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：最小化后还原 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    父窗口模块.最小化(窗口)
    print("结果:", 父窗口模块.还原(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：最大化后还原 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    父窗口模块.最大化(窗口)
    print("结果:", 父窗口模块.还原(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：隐藏后还原 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    父窗口模块.隐藏(窗口)
    print("结果:", 父窗口模块.还原(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，普通窗口还原通常也会返回 True =====")
    窗口 = 父窗口模块.创建("普通窗口", "400x300")
    print("结果:", 父窗口模块.还原(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.还原(None))

    print("\n===== 示例6：应用场景-任务完成后恢复窗口显示 =====")
    窗口 = 父窗口模块.创建("后台任务", "420x260")
    父窗口模块.最小化(窗口)
    任务完成 = True
    if 任务完成:
        print("还原结果:", 父窗口模块.还原(窗口))
    if 窗口:
        窗口.destroy()
