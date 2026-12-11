from __future__ import annotations

from typing import Any, Optional, Tuple


def 取位置(窗口对象: Any) -> Optional[Tuple[int, int]]:
    """获取父窗口当前在屏幕上的位置。

    功能说明:
        这个函数用于读取父窗口左上角在屏幕中的坐标。
        返回结果是 (X坐标, Y坐标) 这种元组。
        常用于记住用户上次把窗口放在哪里，下次再恢复位置。
        窗口对象无效或读取失败时返回 None。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        tuple[int, int] | None: 成功时返回 (X坐标, Y坐标)。失败时返回 None。
    """
    try:
        窗口对象.update_idletasks()
        return int(窗口对象.winfo_x()), int(窗口对象.winfo_y())
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：读取默认位置 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.取位置(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：设置位置后读取 =====")
    窗口 = 父窗口模块.创建("测试", "400x300", 是否居中=False)
    父窗口模块.设置位置(窗口, 100, 120)
    print("结果:", 父窗口模块.取位置(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：居中窗口也可以读取位置 =====")
    窗口 = 父窗口模块.创建("居中窗口", "400x300", 是否居中=True)
    print("结果:", 父窗口模块.取位置(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，坐标为0也可以读取 =====")
    窗口 = 父窗口模块.创建("左上角", "300x200", 是否居中=False)
    父窗口模块.设置位置(窗口, 0, 0)
    print("结果:", 父窗口模块.取位置(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 None =====")
    print("结果:", 父窗口模块.取位置(None))

    print("\n===== 示例6：应用场景-保存窗口当前位置 =====")
    窗口 = 父窗口模块.创建("位置记录", "420x260", 是否居中=False)
    父窗口模块.设置位置(窗口, 200, 160)
    当前位置 = 父窗口模块.取位置(窗口)
    print("准备保存的位置:", 当前位置)
    if 窗口:
        窗口.destroy()
