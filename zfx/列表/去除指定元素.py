from typing import Any, List


def 去除指定元素(序列: List[Any], 目标元素: Any) -> List[Any]:
    """返回移除指定元素后的新列表。

    功能说明:
        - 移除与目标元素相等的所有元素。
        - 不修改原序列，返回新的列表。
        - 如果出现异常，返回空列表。

    Args:
        序列 (List[Any]): 原始列表。
        目标元素 (Any): 要移除的元素。

    Returns:
        List[Any]: 去除指定元素后的列表。如果出现异常，返回空列表。
    """
    try:
        return [x for x in 序列 if x != 目标元素]
    except Exception:
        return []


if __name__ == "__main__":
    print("示例1 · 目标出现两次")
    print(去除指定元素(["茶", "水", "茶"], "茶"))

    print("示例2 · 空列表")
    print(去除指定元素([], "水"))

    print("示例3 · 目标未出现")
    print(去除指定元素(["茶"], "水"))

    print("示例4 · 目标为零")
    print(去除指定元素([0, 1, 0], 0))

    print("示例5 · 缺少列表")
    print(去除指定元素(None, "水"))

    print("示例6 · 应用场景：核对两批订单的商品记录")
    批次 = {"上午": ["杯", "碗", "杯"], "下午": ["碗", "筷"]}
    for 时段, 商品 in 批次.items():
        print(时段, "检查杯子的结果", 去除指定元素(商品, "杯"))
