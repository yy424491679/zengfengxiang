from __future__ import annotations

from typing import Any, Optional


def 取是否可调整大小(窗口对象: Any) -> Optional[bool]:
    """获取父窗口是否允许用户拖拽改变大小。

    功能说明:
        这个函数用于判断父窗口是否可以被用户拖大或拖小。
        返回 True 表示允许调整大小。
        返回 False 表示固定窗口大小。
        窗口对象无效或读取失败时返回 None。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        bool | None: 成功时返回 True 或 False。失败时返回 None。
    """
    try:
        水平可调整, 垂直可调整 = 窗口对象.resizable()
        return bool(水平可调整 and 垂直可调整)
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：读取默认是否可调整大小 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.取是否可调整大小(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：创建固定大小窗口后读取 =====")
    窗口 = 父窗口模块.创建(是否允许调整大小=False)
    print("结果:", 父窗口模块.取是否可调整大小(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：禁止调整后读取 =====")
    窗口 = 父窗口模块.创建()
    父窗口模块.设置是否可调整大小(窗口, False)
    print("结果:", 父窗口模块.取是否可调整大小(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：重新允许调整后读取 =====")
    窗口 = 父窗口模块.创建(是否允许调整大小=False)
    父窗口模块.设置是否可调整大小(窗口, True)
    print("结果:", 父窗口模块.取是否可调整大小(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 None =====")
    print("结果:", 父窗口模块.取是否可调整大小(None))

    print("\n===== 示例6：应用场景-登录窗口必须固定大小 =====")
    窗口 = 父窗口模块.创建("登录", "360x240")
    if 父窗口模块.取是否可调整大小(窗口):
        父窗口模块.设置是否可调整大小(窗口, False)
        print("已经固定登录窗口大小")
    if 窗口:
        窗口.destroy()
