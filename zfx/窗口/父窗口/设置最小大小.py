from __future__ import annotations

from typing import Any, Optional, Sequence, Tuple, Union


窗口大小类型 = Union[str, Sequence[int]]


if __package__:
    from ._解析窗口大小 import _解析窗口大小
else:
    from _解析窗口大小 import _解析窗口大小


def 设置最小大小(窗口对象: Any, 大小: 窗口大小类型) -> bool:
    """设置父窗口允许缩小到的最小尺寸。

    功能说明:
        这个函数用于限制父窗口最小能缩到多大。
        大小支持 "400x300"，也支持 (400, 300)。
        常用于避免用户把窗口拖得太小，导致控件显示不完整。
        设置成功返回 True，设置失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。
        大小 (str | Sequence[int]): 最小窗口大小。

    Returns:
        bool: 设置成功返回 True。失败时返回 False。
    """
    try:
        解析结果 = _解析窗口大小(大小)
        if 解析结果 is None:
            return False
        宽度, 高度 = 解析结果
        窗口对象.minsize(宽度, 高度)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：设置最小大小 =====")
    窗口 = 父窗口模块.创建("测试", "600x400")
    print("结果:", 父窗口模块.设置最小大小(窗口, "300x200"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：使用元组设置最小大小 =====")
    窗口 = 父窗口模块.创建("测试", "600x400")
    print("结果:", 父窗口模块.设置最小大小(窗口, (320, 240)))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：字符串里面有空格也可以 =====")
    窗口 = 父窗口模块.创建("测试", "600x400")
    print("结果:", 父窗口模块.设置最小大小(窗口, " 400 x 300 "))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，大小格式错误会返回 False =====")
    窗口 = 父窗口模块.创建("测试", "600x400")
    print("结果:", 父窗口模块.设置最小大小(窗口, "abc"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.设置最小大小(None, "300x200"))

    print("\n===== 示例6：应用场景-表单窗口不能拖得太小 =====")
    窗口 = 父窗口模块.创建("表单工具", "700x500")
    print("限制结果:", 父窗口模块.设置最小大小(窗口, "500x360"))
    if 窗口:
        窗口.destroy()
