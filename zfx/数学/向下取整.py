import math
from typing import SupportsFloat, Optional


def 向下取整(数值: SupportsFloat) -> Optional[int]:
    """
    返回不大于指定数值的最大整数（向下取整）。

    功能说明:
        - 使用 math.floor 执行向下取整。
        - 支持所有能够转换为 float 的输入类型，例如 int、float、可数值字符串等。
        - 若输入无法转换为数值，返回 None，不抛异常、不打印错误信息。
        - 返回结果始终为 int 类型，适用于数学运算、分页计算、边界处理等场景。

    参数
        数值 (SupportsFloat): 任意可被转换为浮点数的值。

    返回值
        int | None:
            - 成功：返回向下取整后的整数。
            - 失败：返回 None（输入非法或无法转换为 float）。

    使用说明
        - math.floor 的行为：对正数类似于向左取整，对负数则向更小的整数方向取整。
        - 本函数仅封装数值转换与异常处理，不改变 floor 的数学语义。
    """
    try:
        return math.floor(float(数值))
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 正数")
    print(向下取整(3.2))

    print("示例2 · 负数的舍入或绝对值")
    print(向下取整(-2.5))

    print("示例3 · 零值")
    print(向下取整(0))

    print("示例4 · 文本形式的数字")
    print(向下取整("8.75"))

    print("示例5 · 无法解析的文本")
    print(向下取整("未知"))

    print("示例6 · 应用场景：批量整理测量表读数")
    读数表 = {"入口": -2.5, "出口": 3.75, "备用": "未知"}
    for 位置, 读数 in 读数表.items():
        结果 = 向下取整(读数)
        print(位置, "缺少有效读数" if 结果 is None else 结果)
