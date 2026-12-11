from typing import Any, List, Tuple


def 取最大值及索引(序列: List[Any]) -> Tuple[Any, int, bool]:
    """获取序列中的最大值及其索引（不修改原序列）。

    功能说明:
        - 自动根据元素自身的可比较特性计算最大值。
        - 数字类型按数值大小比较。
        - 字符串类型按字符的 Unicode/ASCII 顺序比较（从首字母开始依次比较）。
        - 若最大值在序列中出现多次，则返回第一次出现的位置。
        - 原序列保持不变。

    Args:
        序列 (List[Any]): 要查找的序列。

    Returns:
        Tuple[Any, int, bool]: 最大值；失败时为 None。
            int: 最大值的索引位置；失败时为 -1。
            bool: 是否成功；成功为 True，失败为 False。
    """
    try:
        if not 序列:
            return None, -1, False

        最大值 = max(序列)
        索引 = 序列.index(最大值)
        return 最大值, 索引, True

    except Exception:
        return None, -1, False


if __name__ == "__main__":
    print("示例1 · 三个读数")
    print(取最大值及索引([3, 1, 8]))

    print("示例2 · 只有一个值")
    print(取最大值及索引([5]))

    print("示例3 · 没有读数")
    print(取最大值及索引([]))

    print("示例4 · 包含负数和零")
    print(取最大值及索引([-3, 0, 3]))

    print("示例5 · 缺少列表")
    print(取最大值及索引(None))

    print("示例6 · 应用场景：按班次整理温度读数")
    每日记录 = {"早班": [17, 18, 20], "晚班": [19, 17, 16]}
    for 班次, 温度 in 每日记录.items():
        print(班次, "统计结果", 取最大值及索引(温度))
