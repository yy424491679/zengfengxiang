import math
from typing import SupportsFloat, Optional


def 求平方根(数值: SupportsFloat) -> Optional[float]:
    """
    计算数值的平方根。

    功能说明:
        - 使用 math.sqrt 计算平方根。
        - 支持所有可转换为 float 的输入类型（如 int、float、可数值字符串等）。
        - 若输入为负数，或无法转换为浮点数，则返回 None。
        - 本函数不抛出异常，也不打印错误信息，适合作为底层数学工具函数使用。

    参数
        数值 (SupportsFloat): 需要计算平方根的数值，必须为非负数。

    返回值
        float | None:
            - 成功：返回平方根（float 类型）。
            - 失败：返回 None（如输入非法或数值为负数）。

    使用说明
        - math.sqrt 对负数会报 ValueError，本函数将返回 None 而不是抛异常。
        - 若需要计算复数平方根，应使用 cmath.sqrt()，本函数不处理复数运算。
    """
    try:
        x = float(数值)
        if x < 0:
            return None
        return math.sqrt(x)
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 正整数")
    print(求平方根(9))

    print("示例2 · 零值")
    print(求平方根(0))

    print("示例3 · 负数超出定义域")
    print(求平方根(-1))

    print("示例4 · 带小数的数值")
    print(求平方根(2.5))

    print("示例5 · 非数值输入")
    print(求平方根("未知"))

    print("示例6 · 应用场景：给输入表中的数值生成结果列")
    输入表 = [1, 4, 9, -1]
    for 编号, 数值 in enumerate(输入表, start=1):
        结果 = 求平方根(数值)
        print(编号, 数值, "无法计算" if 结果 is None else 结果)
