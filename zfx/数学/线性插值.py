from typing import SupportsFloat, Optional


def 线性插值(
    起点: SupportsFloat,
    终点: SupportsFloat,
    比例值: SupportsFloat
) -> Optional[float]:
    """根据比例值在线性区间内计算插值（Lerp）。

    功能说明:
        - Lerp 用于根据比例值在线段 [起点, 终点] 内取得对应的中间值。
        - 比例值通常在 0 到 1 范围内：
            t = 0   → 返回起点
            t = 1   → 返回终点
            t = 0.5 → 返回正中间
        - 若比例值超出 0～1，函数仍按数学公式正常外推。
        - 所有输入将尝试转换为 float，失败时返回 None。

    Args:
        起点 (SupportsFloat): 插值起点。
        终点 (SupportsFloat): 插值终点。
        比例值 (SupportsFloat): 插值比例值 t，通常为 0～1 之间的浮点数。

    Returns:
        Optional[float]: 成功：返回插值结果。
            - 失败：返回 None。

    Notes:
        插值公式：
            插值结果 = 起点 + (终点 - 起点) * 比例值


            - 若希望限制比例值范围，可搭配“限制范围（Clamp）”函数使用。
            - 本函数是许多动画、过渡、平滑运动等计算的核心基础。
    """
    try:
        a = float(起点)
        b = float(终点)
        t = float(比例值)

        return a + (b - a) * t

    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 取中点")
    print(线性插值(0, 100, 0.5))

    print("示例2 · 起点比例")
    print(线性插值(10, 20, 0))

    print("示例3 · 终点比例")
    print(线性插值(10, 20, 1))

    print("示例4 · 从大到小变化")
    print(线性插值(20, 10, 0.25))

    print("示例5 · 无法解析的进度")
    print(线性插值(0, 10, "未知"))

    print("示例6 · 应用场景：按动画进度计算横坐标")
    起始位置, 结束位置 = 120, 360
    for 当前帧 in range(0, 11, 2):
        print("帧", 当前帧, "横坐标", 线性插值(起始位置, 结束位置, 当前帧 / 10))
