from decimal import Decimal, ROUND_HALF_UP
from typing import Optional, SupportsFloat


def 保留小数(数值: SupportsFloat, 位数: int) -> Optional[float]:
    """
    将数值保留至指定的小数位数（四舍五入）。

    功能说明:
        - 从数值的字符串表示构建 Decimal，按十进制舍入，再返回 float。
        - 使用 ROUND_HALF_UP，恰在中间时向远离零的方向舍入。
        - 若输入数值无法转换、或位数非法，则返回 None。
        - 全程不抛出异常，适用于数据处理、爬虫、解析转换等稳定性要求较高的场景。

    参数
        数值 (SupportsFloat): 需要处理的数值。可为 int、float、Decimal 或可转换为数值的字符串。
        位数 (int): 小数位数，必须为非负整数。

    返回值
        float | None:
            - 成功：返回保留指定位数后的新浮点数。
            - 失败：返回 None（如位数为负或输入格式非法）。

    使用说明
        - 本函数使用 Decimal('1.00...') 作为量化模板实现精确四舍五入。
        - 若需银行家舍入（Round half to even），应另行使用 round() 函数。

    示例
        >>> 保留小数("2.5", 0)
        3.0
        >>> 保留小数("-2.5", 0)
        -3.0
    """
    try:
        if 位数 < 0:
            return None

        # 使用 Decimal 保证精确运算
        dec_value = Decimal(str(数值))
        模板 = Decimal("1." + ("0" * 位数))  # 例如 "1.00"

        结果 = dec_value.quantize(模板, rounding=ROUND_HALF_UP)
        return float(结果)

    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 保留两位小数")
    print(保留小数(3.14159, 2))

    print("示例2 · 逢五保留整数")
    print(保留小数("2.5", 0))

    print("示例3 · 负数逢五")
    print(保留小数("-2.5", 0))

    print("示例4 · 非法小数位数")
    print(保留小数(3.14, -1))

    print("示例5 · 无效数字")
    print(保留小数("错误", 2))

    print("示例6 · 应用场景：生成两位小数的价格标签")
    原价 = {"茶包": "12.345", "水杯": "8.005"}
    for 商品, 价格 in 原价.items():
        print(f"{商品}：{保留小数(价格, 2):.2f} 元")
