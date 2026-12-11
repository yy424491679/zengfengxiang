from __future__ import annotations

from typing import Any


def 设置位置(窗口对象: Any, X坐标: int, Y坐标: int) -> bool:
    """设置父窗口在屏幕上的位置。

    功能说明:
        这个函数用于移动父窗口的位置。
        X坐标表示窗口距离屏幕左边多少像素。
        Y坐标表示窗口距离屏幕上边多少像素。
        设置成功返回 True，设置失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。
        X坐标 (int): 窗口左上角的 X 坐标。
        Y坐标 (int): 窗口左上角的 Y 坐标。

    Returns:
        bool: 设置成功返回 True。失败时返回 False。
    """
    try:
        x = int(X坐标)
        y = int(Y坐标)
        窗口对象.update_idletasks()
        宽度 = int(窗口对象.winfo_width())
        高度 = int(窗口对象.winfo_height())
        窗口对象.geometry(f"{宽度}x{高度}+{x}+{y}")
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：把窗口放到指定位置 =====")
    窗口 = 父窗口模块.创建("测试", "400x300", 是否居中=False)
    print("结果:", 父窗口模块.设置位置(窗口, 100, 120))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：把窗口放到屏幕左上角 =====")
    窗口 = 父窗口模块.创建("左上角", "300x200", 是否居中=False)
    print("结果:", 父窗口模块.设置位置(窗口, 0, 0))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：坐标传字符串数字也可以 =====")
    窗口 = 父窗口模块.创建("字符串坐标", "300x200", 是否居中=False)
    print("结果:", 父窗口模块.设置位置(窗口, "200", "180"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，负数坐标由系统决定显示效果 =====")
    窗口 = 父窗口模块.创建("负数坐标", "300x200", 是否居中=False)
    print("结果:", 父窗口模块.设置位置(窗口, -20, -20))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.设置位置(None, 100, 100))

    print("\n===== 示例6：应用场景-恢复上次保存的窗口位置 =====")
    上次位置 = (240, 160)
    窗口 = 父窗口模块.创建("恢复位置", "420x260", 是否居中=False)
    print("恢复结果:", 父窗口模块.设置位置(窗口, 上次位置[0], 上次位置[1]))
    if 窗口:
        窗口.destroy()
