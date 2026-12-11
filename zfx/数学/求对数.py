import math
from typing import SupportsFloat, Optional


def 求对数(数值: SupportsFloat, 基数: SupportsFloat = math.e) -> Optional[float]:
    """
    计算指定数值的对数（logarithm）。

    功能说明:
        - 默认计算自然对数（以 e 为底），传入基数可计算任意底的对数。
        - 支持所有可转换为浮点数的类型，例如 int、float、可数值字符串等。
        - 若输入数值 ≤ 0、基数 ≤ 0、基数 == 1，或参数无法转换为数值，将返回 None。
        - 不抛出异常，也不打印错误信息，适合作为底层数学工具函数使用。

    参数
        数值 (SupportsFloat): 要计算对数的数值，必须大于 0。
        基数 (SupportsFloat): 对数的底数，必须大于 0 且不能等于 1。默认使用自然对数底 e。

    返回值
        float | None:
            - 成功：返回对数值。
            - 失败：返回 None（例如参数非法或超出数学定义域）。

    使用说明
        - math.log(x, base) 的数学定义要求：
            - x > 0
            - base > 0 且 base != 1
        - 若需高精度计算，可考虑使用 Decimal.log10 或其他高精度库。
    """
    try:
        x = float(数值)
        b = float(基数)

        if x <= 0:
            return None
        if b <= 0 or b == 1:
            return None

        return math.log(x, b)

    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 以2为底")
    print(求对数(8, 2))

    print("示例2 · 数值为1")
    print(求对数(1))

    print("示例3 · 以10为底")
    print(求对数(100, 10))

    print("示例4 · 零值超出定义域")
    print(求对数(0, 10))

    print("示例5 · 底数为1")
    print(求对数(10, 1))

    print("示例6 · 应用场景：计算翻倍到达目标需要几轮")
    初始数量 = 5
    for 目标 in [10, 20, 40]:
        print("目标", 目标, "翻倍次数", 求对数(目标 / 初始数量, 2))
