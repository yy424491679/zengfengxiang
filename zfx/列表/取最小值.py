from typing import Any, List, Tuple


def 取最小值(序列: List[Any]) -> Tuple[float, bool]:
    """获取序列中的最小值。

    功能说明:
        - 序列必须非空。
        - 所有元素必须为数字类型（int 或 float）。
        - 函数不会修改原序列。
        - 成功返回 (最小值, True)，失败返回 (-1, False)。

    Args:
        序列 (List[Any]): 包含数字的序列。

    Returns:
        Tuple[float, bool]: 最小值 (float): 若失败则为 -1。
            - 是否成功 (bool): 成功为 True；失败为 False。
    """
    try:
        if not 序列:
            return -1, False

        for 元素 in 序列:
            if not isinstance(元素, (int, float)):
                return -1, False

        return min(序列), True
    except Exception:
        return -1, False


if __name__ == "__main__":
    print("示例1 · 三个读数")
    print(取最小值([3, 1, 8]))

    print("示例2 · 只有一个值")
    print(取最小值([5]))

    print("示例3 · 没有读数")
    print(取最小值([]))

    print("示例4 · 包含负数和零")
    print(取最小值([-3, 0, 3]))

    print("示例5 · 缺少列表")
    print(取最小值(None))

    print("示例6 · 应用场景：按班次整理温度读数")
    每日记录 = {"早班": [17, 18, 20], "晚班": [19, 17, 16]}
    for 班次, 温度 in 每日记录.items():
        print(班次, "统计结果", 取最小值(温度))
