from __future__ import annotations
from typing import Any


def _取变量(单选变量: Any) -> Any:
    """从创建控件时返回的结果中取出绑定变量。

    功能说明:
        从创建控件时返回的结果中取出绑定变量，供后续读取或修改选中状态。

    Args:
        单选变量 (tk.Variable | tuple | list): 单选组的 Tk 变量或创建时返回的控件与变量组合。

    Returns:
        Any: 组合输入取第二项。其他输入原样返回。
    """
    if isinstance(单选变量, (tuple, list)) and len(单选变量) >= 2:
        return 单选变量[1]
    return 单选变量


if __name__ == "__main__":
    # 示例1：单独传入对象
    print(_取变量("原对象"))

    # 示例2：传入控件和变量对
    print(_取变量(("控件A","变量A")))

    # 示例3：传入列表
    print(_取变量(["控件B","变量B"]))

    # 示例4：空列表
    print(_取变量([]))

    # 示例5：输入缺失
    print(_取变量(None))

    # 示例6：应用场景，提取多个控件的配对结果
    控件列表 = [("开关甲","状态甲"),("开关乙","状态乙")]
    print([_取变量(一组) for 一组 in 控件列表])
