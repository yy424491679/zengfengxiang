from __future__ import annotations

from typing import Any


def 最大化(窗口对象: Any) -> bool:
    """把父窗口最大化显示。

    功能说明:
        这个函数用于把父窗口放大到系统允许的最大尺寸。
        常用于数据表格、日志窗口、编辑工具等需要大面积显示的界面。
        在 Windows 上通常等同于点击窗口右上角的最大化按钮。
        最大化成功返回 True，失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        bool: 最大化成功返回 True。失败时返回 False。
    """
    try:
        窗口对象.state("zoomed")
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：最大化普通窗口 =====")
    窗口 = 父窗口模块.创建("普通窗口", "400x300")
    print("结果:", 父窗口模块.最大化(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：最大化固定大小窗口 =====")
    窗口 = 父窗口模块.创建("固定窗口", "400x300", 是否允许调整大小=False)
    print("结果:", 父窗口模块.最大化(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：先设置大小再最大化 =====")
    窗口 = 父窗口模块.创建("测试", "300x200")
    父窗口模块.设置大小(窗口, "800x500")
    print("结果:", 父窗口模块.最大化(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，重复最大化通常也会返回 True =====")
    窗口 = 父窗口模块.创建("重复最大化", "400x300")
    父窗口模块.最大化(窗口)
    print("结果:", 父窗口模块.最大化(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.最大化(None))

    print("\n===== 示例6：应用场景-打开报表工具后最大化 =====")
    窗口 = 父窗口模块.创建("报表工具", "800x500")
    print("最大化结果:", 父窗口模块.最大化(窗口))
    if 窗口:
        窗口.destroy()
