from typing import Iterable, SupportsFloat, Optional


def 求平均值(数据序列: Iterable[SupportsFloat]) -> Optional[float]:
    """
    计算数值序列的算术平均值。

    功能说明:
        - 支持任意可迭代的数值序列，如 list、tuple、set、生成器等。
        - 所有元素将尝试转换为 float；若有元素无法转换，将返回 None。
        - 序列为空时返回 None，不抛出异常。
        - 不打印错误信息，适合作为底层数学工具函数使用。
        - 返回 float 类型结果，确保类型一致性。

    参数
        数据序列 (Iterable[SupportsFloat]): 任意可迭代的数值序列。

    返回值
        float | None:
            - 成功：返回平均值（float）。
            - 失败：返回 None（如输入不可转换或序列为空）。

    使用说明
        - 若需要加权平均，可在此基础上扩展。
        - 若需要高精度平均值，可结合 Decimal 使用。
    """
    try:
        数列 = [float(x) for x in 数据序列]

        if not 数列:
            return None

        return float(sum(数列) / len(数列))

    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 计算一组正数")
    print(求平均值([2, 4, 8]))

    print("示例2 · 只有一个读数")
    print(求平均值([5]))

    print("示例3 · 没有样本")
    print(求平均值([]))

    print("示例4 · 读数中包含零")
    print(求平均值([0, 6]))

    print("示例5 · 读数列表中混入文字")
    print(求平均值([2, "无读数"]))

    print("示例6 · 应用场景：按车间统计有效测量值")
    测量记录 = {"甲车间": [2, None, 8], "乙车间": [4, 8, 16]}
    for 车间, 读数 in 测量记录.items():
        有效读数 = [值 for 值 in 读数 if 值 is not None]
        print(车间, 求平均值(有效读数))
