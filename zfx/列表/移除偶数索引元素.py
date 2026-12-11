from typing import Any, List, Tuple


def 移除偶数索引元素(序列: List[Any]) -> Tuple[List[Any], bool]:
    """移除序列中所有偶数索引位置的元素。

    功能说明:
        - 索引从 0 开始，因此移除位置为 0、2、4、6……
        - 成功返回 (新序列, True)，失败返回 ([], False)。

    Args:
        序列 (List[Any]): 要处理的序列。

    Returns:
        Tuple[List[Any], bool]: 新序列 (list): 移除偶数索引元素后的结果；失败时为空列表。
            - 成功 (bool): 成功返回 True，失败返回 False。
    """
    try:
        新序列 = [元素 for 索引, 元素 in enumerate(序列) if 索引 % 2 != 0]
        return 新序列, True
    except Exception:
        return [], False


if __name__ == "__main__":
    print("示例1 · 包含四个位置")
    print(移除偶数索引元素(["甲", "乙", "丙", "丁"]))

    print("示例2 · 只有一个位置")
    print(移除偶数索引元素(["甲"]))

    print("示例3 · 空列表")
    print(移除偶数索引元素([]))

    print("示例4 · 重复元素也占位置")
    print(移除偶数索引元素([1, 1, 2]))

    print("示例5 · 缺少列表")
    print(移除偶数索引元素(None))

    print("示例6 · 应用场景：整理两组按时间记录的样本")
    分组 = {"上午": ["08:00", "09:00", "10:00"], "下午": ["14:00", "15:00"]}
    for 时段, 时间点 in 分组.items():
        print(时段, 移除偶数索引元素(时间点))
