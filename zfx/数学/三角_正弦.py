import math
from typing import SupportsFloat, Optional

def 三角_正弦(角度: SupportsFloat) -> Optional[float]:
    """
    计算角度制数值的正弦值（sin）。

    功能说明:
        - 输入为角度制（degrees），内部自动转换为弧度制（radians）。
        - 支持所有可转换为 float 的类型。
        - 若输入无法转换为浮点数，则返回 None。

    参数
        角度 (SupportsFloat): 角度制的角度值。

    返回值
        float | None:
            - 成功：返回正弦值（范围 [-1, 1]）。
            - 失败：返回 None。

    使用说明
        - 等价于：math.sin(math.radians(角度))。
        - 与三角_余弦 一样，统一使用角度制输入的封装形式。
    """
    try:
        弧度 = math.radians(float(角度))
        return math.sin(弧度)
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 输入30度")
    print(三角_正弦(30))

    print("示例2 · 零度方向")
    print(三角_正弦(0))

    print("示例3 · 顺时针的负角")
    print(三角_正弦(-45))

    print("示例4 · 从文本读取角度")
    print(三角_正弦("60"))

    print("示例5 · 输入无法解析的方向")
    print(三角_正弦("东"))

    print("示例6 · 应用场景：制作角度值速查表")
    角度列表 = [0, 30, 45, 60]
    for 角度 in 角度列表:
        print(角度, "度，对应数值", round(三角_正弦(角度), 4))
