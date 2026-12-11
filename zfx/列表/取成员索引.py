from typing import Any, List


def 取成员索引(序列: List[Any], 目标成员: Any) -> int:
    """获取目标成员在序列中首次出现的索引。

    功能说明:
        - 使用序列的 index 方法查找目标成员的位置。
        - 如果目标成员不存在，返回 -1。
        - 如果出现异常（如序列不是可索引对象），返回 -1。

    Args:
        序列 (List[Any]): 包含元素的列表。
        目标成员 (Any): 要查找的成员。

    Returns:
        int: 目标成员的索引位置；如果不存在或发生异常，返回 -1。
    """
    try:
        return 序列.index(目标成员)
    except ValueError:
        return -1
    except Exception:
        return -1


if __name__ == "__main__":
    print("示例1 · 目标出现两次")
    print(取成员索引(["茶", "水", "茶"], "茶"))

    print("示例2 · 空列表")
    print(取成员索引([], "水"))

    print("示例3 · 目标未出现")
    print(取成员索引(["茶"], "水"))

    print("示例4 · 目标为零")
    print(取成员索引([0, 1, 0], 0))

    print("示例5 · 缺少列表")
    print(取成员索引(None, "水"))

    print("示例6 · 应用场景：核对两批订单的商品记录")
    批次 = {"上午": ["杯", "碗", "杯"], "下午": ["碗", "筷"]}
    for 时段, 商品 in 批次.items():
        print(时段, "检查杯子的结果", 取成员索引(商品, "杯"))
