from __future__ import annotations

from typing import Any


def 设置置顶(窗口对象: Any, 是否置顶: bool = True) -> bool:
    """设置父窗口是否保持在其他窗口上方。

    功能说明:
        这个函数用于控制父窗口是否置顶显示。
        True 表示置顶，False 表示取消置顶。
        常用于提醒窗口、工具窗口、临时监控窗口等场景。
        设置成功返回 True，设置失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。
        是否置顶 (bool): True 表示置顶，False 表示取消置顶。 默认值为 True。

    Returns:
        bool: 设置成功返回 True。失败时返回 False。
    """
    try:
        窗口对象.attributes("-topmost", bool(是否置顶))
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：设置窗口置顶 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置置顶(窗口, True))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：取消窗口置顶 =====")
    窗口 = 父窗口模块.创建(是否置顶=True)
    print("结果:", 父窗口模块.设置置顶(窗口, False))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：不传第二个参数默认置顶 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置置顶(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，传入1也会当作 True =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置置顶(窗口, 1))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.设置置顶(None, True))

    print("\n===== 示例6：应用场景-任务完成时临时置顶提醒 =====")
    窗口 = 父窗口模块.创建("任务提醒", "360x220")
    任务完成 = True
    if 任务完成:
        print("置顶结果:", 父窗口模块.设置置顶(窗口, True))
    if 窗口:
        窗口.destroy()
