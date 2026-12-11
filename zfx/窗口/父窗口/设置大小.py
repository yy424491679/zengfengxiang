from __future__ import annotations

from typing import Any, Optional, Sequence, Tuple, Union


窗口大小类型 = Union[str, Sequence[int]]


if __package__:
    from ._解析窗口大小 import _解析窗口大小
else:
    from _解析窗口大小 import _解析窗口大小


def 设置大小(窗口对象: Any, 大小: 窗口大小类型) -> bool:
    """修改已有窗口的宽度和高度。

    功能说明:
        这个函数用于修改已有窗口的宽度和高度。
        大小支持 "800x600" 字符串，也支持 (800, 600) 这样的序列。
        设置后窗口会立即调整尺寸。
        窗口对象无效或大小参数非法时返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 要调整大小的窗口对象。
        大小 (str | Sequence[int]): 新窗口大小，例如 "800x600" 或 (800, 600)。

    Returns:
        bool: 设置成功返回 True。失败时返回 False。
    """
    try:
        解析结果 = _解析窗口大小(大小)
        if 解析结果 is None:
            return False
        宽度, 高度 = 解析结果
        窗口对象.geometry(f"{宽度}x{高度}")
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块
    print("===== 示例1：使用字符串设置大小 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置大小(窗口, "400x300"))
    窗口.destroy()

    print("\n===== 示例2：使用元组设置大小 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置大小(窗口, (500, 350)))
    窗口.destroy()

    print("\n===== 示例3：大小字符串带空格 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置大小(窗口, " 600 x 400 "))
    窗口.destroy()

    print("\n===== 示例4：大小格式错误 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置大小(窗口, "abc"))
    窗口.destroy()

    print("\n===== 示例5：窗口对象无效 =====")
    print("结果:", 父窗口模块.设置大小(None, "300x200"))

    print("\n===== 示例6：应用场景-根据模式调整窗口大小 =====")
    窗口 = 父窗口模块.创建("编辑模式", "300x200")
    print("结果:", 父窗口模块.设置大小(窗口, "800x500"))
    窗口.destroy()
