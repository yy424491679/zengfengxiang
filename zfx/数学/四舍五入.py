from typing import SupportsFloat, Optional


def 四舍五入(数值: SupportsFloat, 小数位数: int = 0) -> Optional[float]:
    """
    对数值执行四舍五入，并保留指定的小数位数。

    功能说明:
        - 基于 Python 内置 round() 实现四舍五入。
        - 支持所有可转换为浮点数的类型，例如 int、float、可数值字符串等。
        - 当小数位数为 0 时，返回值仍为 float 类型（例如 3 → 3.0）。
        - 若输入无法转换为 float，返回 None 而不是抛出异常。
        - 浮点值恰在中间时取偶数；如需十进制逢五向远离零方向舍入，可用 保留小数。

    参数
        数值 (SupportsFloat): 需要四舍五入的数值。
        小数位数 (int): 保留的小数位数，默认为 0。

    返回值
        float | None:
            - 成功：返回四舍五入后的浮点数。
            - 失败：返回 None（例如输入非法、无法转换为数值）。

    使用说明
        - 输入先转为二进制浮点数，十进制小数可能不能被精确表示。

    示例
        >>> 四舍五入(2.5)
        2.0
        >>> 四舍五入(-2.5)
        -2.0
    """
    try:
        return float(round(float(数值), 小数位数))
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 正数")
    print(四舍五入(3.2))

    print("示例2 · 负数的舍入或绝对值")
    print(四舍五入(-2.5))

    print("示例3 · 零值")
    print(四舍五入(0))

    print("示例4 · 文本形式的数字")
    print(四舍五入("8.75"))

    print("示例5 · 无法解析的文本")
    print(四舍五入("未知"))

    print("示例6 · 应用场景：批量整理测量表读数")
    读数表 = {"入口": -2.5, "出口": 3.75, "备用": "未知"}
    for 位置, 读数 in 读数表.items():
        结果 = 四舍五入(读数)
        print(位置, "缺少有效读数" if 结果 is None else 结果)
