from __future__ import annotations
from typing import Any


def _取控件(复选框对象: Any) -> Any:
    """从复选框的创建结果中取出控件本身。

    功能说明:
        从复选框的创建结果中取出控件本身，供后续读取文字或设置状态。

    Args:
        复选框对象 (tk.Checkbutton | tuple | list): 复选框本身，或以控件为首项的创建结果。

    Returns:
        Any: 组合输入取第一项。其他输入原样返回。
    """
    if isinstance(复选框对象, (tuple, list)) and len(复选框对象) >= 1:
        return 复选框对象[0]
    return 复选框对象


if __name__ == "__main__":
    # 示例1：单独传入对象
    print(_取控件("原对象"))

    # 示例2：传入控件和变量对
    print(_取控件(("控件A","变量A")))

    # 示例3：传入列表
    print(_取控件(["控件B","变量B"]))

    # 示例4：空列表
    print(_取控件([]))

    # 示例5：输入缺失
    print(_取控件(None))

    # 示例6：应用场景，提取多个控件的配对结果
    控件列表 = [("开关甲","状态甲"),("开关乙","状态乙")]
    print([_取控件(一组) for 一组 in 控件列表])
