import math
from typing import SupportsFloat, Optional

def 反三角_正弦(数值: SupportsFloat) -> Optional[float]:
    """
    计算反正弦值（arcsin），返回弧度制结果。

    功能说明:
        - 计算 arcsin(数值)，返回弧度制角度。
        - 输入必须在 [-1, 1] 范围内，否则数学上无定义，将返回 None。
        - 支持所有可转换为 float 的类型。

    参数
        数值 (SupportsFloat): 需要计算反正弦的数值。

    返回值
        float | None:
            - 成功：返回反正弦值（弧度）。
            - 失败：返回 None（输入格式非法或超出 [-1, 1]）。

    使用说明
        - 等价于：math.asin(数值)。
        - 返回值范围通常为 [-π/2, π/2]。
    """
    try:
        x = float(数值)
        return math.asin(x)
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 查询比值对应弧度")
    print(反三角_正弦(0.5))

    print("示例2 · 零比值")
    print(反三角_正弦(0))

    print("示例3 · 正一边界")
    print(反三角_正弦(1))

    print("示例4 · 负一边界")
    print(反三角_正弦(-1))

    print("示例5 · 无法转换的比值")
    print(反三角_正弦("角度"))

    print("示例6 · 应用场景：把测量比值换算成角度")
    import math
    读数 = [0, 0.5, 1]
    for 比值 in 读数:
        弧度 = 反三角_正弦(比值)
        print(比值, "对应角度", round(math.degrees(弧度), 2))
