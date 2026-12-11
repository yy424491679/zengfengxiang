from typing import Iterable, SupportsFloat, Optional, List


def 求中位数(数据序列: Iterable[SupportsFloat]) -> Optional[float]:
    """
    计算数值序列的中位数。

    功能说明:
        - 支持所有可迭代且其元素可转换为浮点数的序列（如 list、tuple、set、生成器等）。
        - 自动将序列中的每个元素转换为 float 类型。
        - 不会修改调用方传入的原始序列（内部会创建副本）。
        - 空序列返回 None，不抛出异常。
        - 对偶数个元素的序列，采用“两中间值均值法”，符合统计学标准定义。

    参数
        数据序列 (Iterable[SupportsFloat]): 任意可迭代的数值序列。

    返回值
        float | None:
            - 成功时返回计算出的中位数。
            - 序列为空或元素无法转换为数值时返回 None。

    使用说明
        - 本函数不依赖第三方库。
        - 若序列非常大，可考虑使用分区选择算法以提高性能（本实现专注稳定性与可读性）。
    """
    try:
        数列: List[float] = [float(x) for x in 数据序列]

        if not 数列:
            return None

        数列.sort()
        n = len(数列)
        mid = n // 2

        if n % 2 == 0:
            return (数列[mid - 1] + 数列[mid]) / 2
        else:
            return 数列[mid]

    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 计算一组正数")
    print(求中位数([2, 4, 8]))

    print("示例2 · 只有一个读数")
    print(求中位数([5]))

    print("示例3 · 没有样本")
    print(求中位数([]))

    print("示例4 · 读数中包含零")
    print(求中位数([0, 6]))

    print("示例5 · 读数列表中混入文字")
    print(求中位数([2, "无读数"]))

    print("示例6 · 应用场景：按车间统计有效测量值")
    测量记录 = {"甲车间": [2, None, 8], "乙车间": [4, 8, 16]}
    for 车间, 读数 in 测量记录.items():
        有效读数 = [值 for 值 in 读数 if 值 is not None]
        print(车间, 求中位数(有效读数))
