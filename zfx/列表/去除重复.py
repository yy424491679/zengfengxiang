from typing import Any, List


def 去除重复(序列: List[Any]) -> List[Any]:
    """去除序列中的重复元素，并保持原有顺序。

    功能说明:
        - 使用顺序稳定的方式进行去重。
        - 仅保留首次出现的元素，后续重复元素将被忽略。
        - 元素必须可哈希。含字典、列表等不可哈希成员时，整次调用返回空列表。

    Args:
        序列 (List[Any]): 包含元素的列表。

    Returns:
        List[Any]: 去重后的新列表。如果出现异常，返回空列表。
    """
    try:
        已见 = set()
        新列表 = []
        for 元素 in 序列:
            if 元素 not in 已见:
                已见.add(元素)
                新列表.append(元素)
        return 新列表
    except Exception:
        return []


if __name__ == "__main__":
    print("示例1 · 含有重复商品")
    print(去除重复(["茶", "水", "茶"]))

    print("示例2 · 单个商品")
    print(去除重复(["茶"]))

    print("示例3 · 空列表")
    print(去除重复([]))

    print("示例4 · 元素本身也是列表")
    print(去除重复([[1], [1]]))

    print("示例5 · 无效输入")
    print(去除重复(None))

    print("示例6 · 应用场景：按货架整理商品登记")
    货架记录 = {"甲": ["杯", "杯", "盘"], "乙": ["碗", "筷"]}
    for 货架, 商品 in 货架记录.items():
        print(货架, "登记检查结果", 去除重复(商品))
