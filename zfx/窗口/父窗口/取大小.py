from __future__ import annotations

from typing import Any, Optional, Tuple


def 取大小(窗口对象: Any) -> Optional[Tuple[int, int]]:
    """获取父窗口当前的宽度和高度。

    功能说明:
        这个函数用于读取父窗口当前大小。
        返回结果是 (宽度, 高度) 这种元组。
        常用于根据窗口大小调整控件、记录用户窗口尺寸等场景。
        窗口对象无效或读取失败时返回 None。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        tuple[int, int] | None: 成功时返回 (宽度, 高度)。失败时返回 None。
    """
    try:
        窗口对象.update_idletasks()
        return int(窗口对象.winfo_width()), int(窗口对象.winfo_height())
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：读取默认窗口大小 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.取大小(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：读取指定窗口大小 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.取大小(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：设置大小后再读取 =====")
    窗口 = 父窗口模块.创建("测试", "300x200")
    父窗口模块.设置大小(窗口, "500x350")
    print("结果:", 父窗口模块.取大小(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，固定大小窗口也可以读取大小 =====")
    窗口 = 父窗口模块.创建("固定", "360x240", 是否允许调整大小=False)
    print("结果:", 父窗口模块.取大小(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 None =====")
    print("结果:", 父窗口模块.取大小(None))

    print("\n===== 示例6：应用场景-根据窗口宽度判断布局 =====")
    窗口 = 父窗口模块.创建("布局判断", "900x500")
    大小 = 父窗口模块.取大小(窗口)
    if 大小 and 大小[0] >= 800:
        print("可以使用宽屏布局")
    if 窗口:
        窗口.destroy()
