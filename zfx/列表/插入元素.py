from typing import Any, List, Tuple


def 插入元素(序列: List[Any], 位置: int, 元素: Any) -> Tuple[List[Any], bool]:
    """在指定位置插入一个元素并返回新序列。

    功能说明:
        - 不修改原序列。
        - 若位置越界，将在序列尾部插入。
        - 成功返回 (新序列, True)，失败返回 ([], False)。

    Args:
        序列 (List[Any]): 原始序列。
        位置 (int): 插入位置索引。
        元素 (Any): 要插入的元素。

    Returns:
        Tuple[List[Any], bool]: 新序列 (list): 插入后的序列；失败时为空列表。
            - 成功 (bool): 成功返回 True，失败返回 False。
    """
    try:
        新序列 = 序列.copy()

        if 位置 < 0:
            位置 = 0
        elif 位置 > len(新序列):
            位置 = len(新序列)

        新序列.insert(位置, 元素)
        return 新序列, True
    except Exception:
        return [], False


if __name__ == "__main__":
    print("示例1 · 插入中间")
    print(插入元素(["甲", "丙"], 1, "乙"))

    print("示例2 · 空列表中插入")
    print(插入元素([], 0, "首项"))

    print("示例3 · 插到开头")
    print(插入元素([1, 2], 0, 0))

    print("示例4 · 索引越过末尾")
    print(插入元素([1], 9, 2))

    print("示例5 · 缺少列表")
    print(插入元素(None, 0, 1))

    print("示例6 · 应用场景：插入临时会议并核对新顺序")
    日程 = ["晨会", "交接"]
    新日程, 成功 = 插入元素(日程, 1, "客户会议")
    for 序号, 会议 in enumerate(新日程, start=1):
        print(序号, 会议)
