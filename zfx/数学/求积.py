import math
from typing import Iterable, SupportsFloat, Optional, List


def 求积(数据序列: Iterable[SupportsFloat]) -> Optional[float]:
    """计算数值序列中所有元素的乘积。

    功能说明:
        - 支持任意可迭代的数值序列。
        - 自动将每个元素转换为 float。
        - 输入为空或转换失败时返回 None。
        - 使用 math.prod 执行高效乘积运算。

    Args:
        数据序列 (Iterable[SupportsFloat]): 任意可迭代的数值序列。

    Returns:
        Optional[float]: 成功返回乘积，失败返回 None。
    """
    try:
        数列: List[float] = [float(x) for x in 数据序列]
        if not 数列:
            return None
        return math.prod(数列)
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 计算一组正数")
    print(求积([2, 4, 8]))

    print("示例2 · 只有一个读数")
    print(求积([5]))

    print("示例3 · 没有样本")
    print(求积([]))

    print("示例4 · 读数中包含零")
    print(求积([0, 6]))

    print("示例5 · 读数列表中混入文字")
    print(求积([2, "无读数"]))

    print("示例6 · 应用场景：按车间统计有效测量值")
    测量记录 = {"甲车间": [2, None, 8], "乙车间": [4, 8, 16]}
    for 车间, 读数 in 测量记录.items():
        有效读数 = [值 for 值 in 读数 if 值 is not None]
        print(车间, 求积(有效读数))
