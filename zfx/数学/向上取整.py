import math
from typing import SupportsFloat, Optional


def 向上取整(数值: SupportsFloat) -> Optional[int]:
    """
    返回不小于指定数值的最小整数（向上取整）。

    功能说明:
        - 使用标准库 math.ceil 执行向上取整。
        - 支持所有可转换为 float 的输入（如 int、float、可数值字符串等）。
        - 若输入无法转换为数值，将返回 None，而不会抛出异常或打印错误信息。
        - 返回值为整数类型，适用于数学运算、分页逻辑、数据处理等场景。

    参数
        数值 (SupportsFloat): 任意可转换为浮点数的数值类型。

    返回值
        int | None:
            - 成功：返回向上取整后的整数值。
            - 失败：返回 None（如输入格式非法）。

    使用说明
        - math.ceil 始终返回 int 类型，即使输入为浮点数。
        - 本函数仅对数值转换与错误处理做封装，不改变 ceil 的行为。
    """
    try:
        return math.ceil(float(数值))
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 正数")
    print(向上取整(3.2))

    print("示例2 · 负数的舍入或绝对值")
    print(向上取整(-2.5))

    print("示例3 · 零值")
    print(向上取整(0))

    print("示例4 · 文本形式的数字")
    print(向上取整("8.75"))

    print("示例5 · 无法解析的文本")
    print(向上取整("未知"))

    print("示例6 · 应用场景：批量整理测量表读数")
    读数表 = {"入口": -2.5, "出口": 3.75, "备用": "未知"}
    for 位置, 读数 in 读数表.items():
        结果 = 向上取整(读数)
        print(位置, "缺少有效读数" if 结果 is None else 结果)
