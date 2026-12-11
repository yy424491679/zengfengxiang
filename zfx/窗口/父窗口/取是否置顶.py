from __future__ import annotations

from typing import Any, Optional


def 取是否置顶(窗口对象: Any) -> Optional[bool]:
    """获取父窗口当前是否置顶。

    功能说明:
        这个函数用于判断父窗口是否保持在其他窗口上方。
        返回 True 表示窗口置顶。
        返回 False 表示窗口没有置顶。
        窗口对象无效或读取失败时返回 None。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        bool | None: 成功时返回 True 或 False。失败时返回 None。
    """
    try:
        return bool(int(窗口对象.attributes("-topmost")))
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：读取默认置顶状态 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.取是否置顶(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：设置置顶后读取 =====")
    窗口 = 父窗口模块.创建()
    父窗口模块.设置置顶(窗口, True)
    print("结果:", 父窗口模块.取是否置顶(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：取消置顶后读取 =====")
    窗口 = 父窗口模块.创建(是否置顶=True)
    父窗口模块.设置置顶(窗口, False)
    print("结果:", 父窗口模块.取是否置顶(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，重复设置后读取最终状态 =====")
    窗口 = 父窗口模块.创建()
    父窗口模块.设置置顶(窗口, True)
    父窗口模块.设置置顶(窗口, False)
    print("结果:", 父窗口模块.取是否置顶(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 None =====")
    print("结果:", 父窗口模块.取是否置顶(None))

    print("\n===== 示例6：应用场景-未置顶时自动置顶提醒窗口 =====")
    窗口 = 父窗口模块.创建("提醒", "360x220")
    if 父窗口模块.取是否置顶(窗口) is False:
        父窗口模块.设置置顶(窗口, True)
        print("已经设置为置顶")
    if 窗口:
        窗口.destroy()
