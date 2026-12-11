import math
from typing import SupportsInt, Optional


def 求最小公倍数(a: SupportsInt, b: SupportsInt) -> Optional[int]:
    """
    计算两个整数的最小公倍数（Least Common Multiple, LCM）。

    功能说明:
        - 使用公式 lcm(a, b) = |a * b| // gcd(a, b) 计算最小公倍数。
        - 输入将自动转换为整数；若无法转换则返回 None。
        - 若任一输入为 0，则最小公倍数为 0（符合数学定义）。
        - 本函数不抛出异常，也不打印错误信息。

    参数
        a (SupportsInt): 第一个整数或可转换为整数的值。
        b (SupportsInt): 第二个整数或可转换为整数的值。

    返回值
        int | None:
            - 成功：返回最小公倍数（非负整数）。
            - 失败：返回 None（如输入无法转换为整数）。

    使用说明
        - 数学性质：
            * lcm(a, 0) = 0
            * lcm(0, b) = 0
            * lcm(0, 0) = 0
        - 结果永远为非负整数，即使 a 或 b 为负数。
    """
    try:
        x = int(a)
        y = int(b)

        if x == 0 or y == 0:
            return 0

        return abs(x * y) // math.gcd(x, y)

    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 两个周期")
    print(求最小公倍数(6, 8))

    print("示例2 · 两个相同周期")
    print(求最小公倍数(4, 4))

    print("示例3 · 有一个零")
    print(求最小公倍数(0, 12))

    print("示例4 · 包含负数")
    print(求最小公倍数(-6, 9))

    print("示例5 · 无效数值")
    print(求最小公倍数("无", 4))

    print("示例6 · 应用场景：计算设备再次同时巡检的时间")
    甲周期, 乙周期 = 6, 8
    间隔 = 求最小公倍数(甲周期, 乙周期)
    print("两台设备在第", 间隔, "分钟再次同时巡检")
