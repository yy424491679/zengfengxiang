from typing import SupportsFloat, Optional


def 取绝对值(数值: SupportsFloat) -> Optional[float]:
    """
    返回指定数值的绝对值。

    功能说明:
        - 等价于内置 abs() 的封装，并确保返回类型为 float。
        - 接受所有可转换为浮点数的类型（int、float、可数值字符串等）。
        - 若输入无法转换为数值，则捕获异常并返回 None。
        - 本函数不打印错误信息，适合作为底层工具函数在数据处理中稳定使用。

    参数
        数值 (SupportsFloat): 任意可转换为浮点数的数值类型。

    返回值
        float | None:
            - 成功：返回绝对值（float 类型）。
            - 失败：返回 None（输入无法转换为数值时）。

    使用说明
        - 内置 abs() 对绝对值处理效率最高，本函数仅做兼容封装。
    """
    try:
        return float(abs(float(数值)))
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 正数")
    print(取绝对值(3.2))

    print("示例2 · 负数的舍入或绝对值")
    print(取绝对值(-2.5))

    print("示例3 · 零值")
    print(取绝对值(0))

    print("示例4 · 文本形式的数字")
    print(取绝对值("8.75"))

    print("示例5 · 无法解析的文本")
    print(取绝对值("未知"))

    print("示例6 · 应用场景：批量整理测量表读数")
    读数表 = {"入口": -2.5, "出口": 3.75, "备用": "未知"}
    for 位置, 读数 in 读数表.items():
        结果 = 取绝对值(读数)
        print(位置, "缺少有效读数" if 结果 is None else 结果)
