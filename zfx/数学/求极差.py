from typing import Iterable, SupportsFloat, Optional, List


def 求极差(数据序列: Iterable[SupportsFloat]) -> Optional[float]:
    """
    计算数值序列的极差（最大值与最小值之差）。

    功能说明:
        - 自动将所有元素转换为 float。
        - 若序列为空、无法转换或包含非法值，返回 None。
        - 极差用于衡量数据的分布范围。

    参数
        数据序列 (Iterable[SupportsFloat]): 任意可迭代的数值序列。

    返回值
        float | None:
            - 成功：返回极差（float）
            - 失败：返回 None

    使用说明
        - 极差 = max(序列) - min(序列)
    """
    try:
        数列: List[float] = [float(x) for x in 数据序列]
        if not 数列:
            return None
        return max(数列) - min(数列)
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 计算一组正数")
    print(求极差([2, 4, 8]))

    print("示例2 · 只有一个读数")
    print(求极差([5]))

    print("示例3 · 没有样本")
    print(求极差([]))

    print("示例4 · 读数中包含零")
    print(求极差([0, 6]))

    print("示例5 · 读数列表中混入文字")
    print(求极差([2, "无读数"]))

    print("示例6 · 应用场景：按车间统计有效测量值")
    测量记录 = {"甲车间": [2, None, 8], "乙车间": [4, 8, 16]}
    for 车间, 读数 in 测量记录.items():
        有效读数 = [值 for 值 in 读数 if 值 is not None]
        print(车间, 求极差(有效读数))
