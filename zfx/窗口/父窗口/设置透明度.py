from __future__ import annotations

from typing import Any


def 设置透明度(窗口对象: Any, 透明度: float) -> bool:
    """设置父窗口透明度。

    功能说明:
        这个函数用于让父窗口变透明或恢复不透明。
        透明度范围是 0 到 1。
        0 表示完全透明，1 表示完全不透明。
        设置成功返回 True，设置失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。
        透明度 (float): 0 到 1 之间的小数。

    Returns:
        bool: 设置成功返回 True。失败时返回 False。
    """
    try:
        值 = float(透明度)
        if 值 < 0 or 值 > 1:
            return False
        窗口对象.attributes("-alpha", 值)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：设置为半透明 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置透明度(窗口, 0.5))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：恢复完全不透明 =====")
    窗口 = 父窗口模块.创建()
    父窗口模块.设置透明度(窗口, 0.6)
    print("结果:", 父窗口模块.设置透明度(窗口, 1))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：字符串数字也可以 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置透明度(窗口, "0.8"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，透明度超过范围会返回 False =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置透明度(窗口, 1.5))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.设置透明度(None, 0.8))

    print("\n===== 示例6：应用场景-让辅助窗口稍微透明 =====")
    窗口 = 父窗口模块.创建("辅助窗口", "360x220")
    print("透明设置:", 父窗口模块.设置透明度(窗口, 0.85))
    if 窗口:
        窗口.destroy()
