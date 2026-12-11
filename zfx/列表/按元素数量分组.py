from typing import Any, List, Tuple


def 按元素数量分组(序列: List[Any], 组大小: int) -> Tuple[List[List[Any]], bool]:
    """按指定大小对序列进行分组。

    功能说明:
        - 按组大小切片生成子序列。
        - 成功返回 (分组结果, True)，失败返回 ([], False)。

    Args:
        序列 (List[Any]): 要分组的序列。
        组大小 (int): 每个分组的大小。

    Returns:
        Tuple[List[List[Any]], bool]: 分组结果 (list): 失败时为空列表。
            - 成功 (bool): 成功返回 True，失败返回 False。
    """
    try:
        if 组大小 <= 0:
            return [], False

        分组结果 = [
           序列[i : i + 组大小]
            for i in range(0, len(序列), 组大小)
        ]
        return 分组结果, True
    except Exception:
        return [], False


if __name__ == "__main__":
    print("示例1 · 末组未满")
    print(按元素数量分组([1, 2, 3, 4, 5], 2))

    print("示例2 · 组大小超过总数")
    print(按元素数量分组([1, 2], 8))

    print("示例3 · 空数据")
    print(按元素数量分组([], 2))

    print("示例4 · 每组一项")
    print(按元素数量分组([1, 2], 1))

    print("示例5 · 非法组大小")
    print(按元素数量分组([1, 2], 0))

    print("示例6 · 应用场景：生成分批处理计划")
    订单号 = ["A01", "A02", "A03", "A04", "A05"]
    批次列表, 成功 = 按元素数量分组(订单号, 2)
    for 批号, 本批 in enumerate(批次列表, start=1):
        print("第", 批号, "批", 本批)
