import math
from typing import Iterable, SupportsFloat, Optional, List


def 求几何平均值(数据序列: Iterable[SupportsFloat]) -> Optional[float]:
    """计算数值序列的几何平均值。

    功能说明:
        - 几何平均值适用于比率、倍数、增长率等场景。
        - 所有元素必须为正数，否则几何平均值无定义。
        - 输入为空、存在非正数或类型转换失败时返回 None。

    Args:
        数据序列 (Iterable[SupportsFloat]): 任意可迭代的数值序列。

    Returns:
        Optional[float]: 成功返回几何平均值，失败返回 None。
    """
    try:
        数列: List[float] = [float(x) for x in 数据序列]
        n = len(数列)

        if n == 0:
            return None
        if any(x <= 0 for x in 数列):
            return None

        乘积 = math.prod(数列)
        return 乘积 ** (1.0 / n)

    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 计算一组正数")
    print(求几何平均值([2, 4, 8]))

    print("示例2 · 只有一个读数")
    print(求几何平均值([5]))

    print("示例3 · 没有样本")
    print(求几何平均值([]))

    print("示例4 · 读数中包含零")
    print(求几何平均值([0, 6]))

    print("示例5 · 读数列表中混入文字")
    print(求几何平均值([2, "无读数"]))

    print("示例6 · 应用场景：按车间统计有效测量值")
    测量记录 = {"甲车间": [2, None, 8], "乙车间": [4, 8, 16]}
    for 车间, 读数 in 测量记录.items():
        有效读数 = [值 for 值 in 读数 if 值 is not None]
        print(车间, 求几何平均值(有效读数))
