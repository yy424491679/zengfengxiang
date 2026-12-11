from typing import Any, List, Tuple


def 排序(序列: List[Any], 逆序: bool = False) -> Tuple[List[Any], bool]:
    """对序列进行排序。

    功能说明:
        - 使用 sorted() 进行排序，不修改原序列。
        - 支持升序和逆序。
        - 成功返回 (排序结果, True)，失败返回 ([], False)。

    Args:
        序列 (List[Any]): 要排序的序列。
        逆序 (bool): 是否逆序排序，默认 False(升序)。

    Returns:
        Tuple[List[Any], bool]: 排序结果 (list): 失败时为空列表。
            - 成功 (bool): 成功返回 True，失败返回 False。
    """
    try:
        结果 = sorted(序列, reverse=逆序)
        return 结果, True
    except Exception:
        return [], False


if __name__ == "__main__":
    print("示例1 · 升序")
    print(排序([8, 2, 3]))

    print("示例2 · 降序")
    print(排序([8, 2, 3], 逆序=True))

    print("示例3 · 空列表")
    print(排序([]))

    print("示例4 · 有重复值")
    print(排序([2, 2, 1]))

    print("示例5 · 混有不可比较的值")
    print(排序([1, "二"]))

    print("示例6 · 应用场景：整理前台候诊号码")
    候诊号 = [8, 2, 5, 9]
    排队顺序, 成功 = 排序(候诊号)
    for 次序, 号码 in enumerate(排队顺序, start=1):
        print("第", 次序, "位", 号码)
