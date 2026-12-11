from typing import Any, List, Tuple


def 求和(序列: List[Any]) -> Tuple[float, bool]:
    """求序列中所有数字元素的总和。

    功能说明:
        - 所有元素必须为数字类型（int 或 float）。
        - 成功返回 (总和, True)，失败返回 (-1, False)。

    Args:
        序列 (List[Any]): 包含数字的序列。

    Returns:
        Tuple[float, bool]: 总和 (float): 序列中元素的和；失败时为 -1。
            - 成功 (bool): 成功返回 True，失败返回 False。
    """
    try:
        for 元素 in 序列:
            if not isinstance(元素, (int, float)):
                return -1, False

        return sum(序列), True
    except Exception:
        return -1, False


if __name__ == "__main__":
    print("示例1 · 三个读数")
    print(求和([3, 1, 8]))

    print("示例2 · 只有一个值")
    print(求和([5]))

    print("示例3 · 没有读数")
    print(求和([]))

    print("示例4 · 包含负数和零")
    print(求和([-3, 0, 3]))

    print("示例5 · 缺少列表")
    print(求和(None))

    print("示例6 · 应用场景：按班次整理温度读数")
    每日记录 = {"早班": [17, 18, 20], "晚班": [19, 17, 16]}
    for 班次, 温度 in 每日记录.items():
        print(班次, "统计结果", 求和(温度))
