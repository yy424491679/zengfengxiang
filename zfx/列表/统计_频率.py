from typing import Any, List, Dict


def 统计_频率(序列: List[Any]) -> Dict[Any, int]:
    """统计序列中每个元素的出现次数（频率统计）。

    功能说明:
        - 遍历整个序列，对每个元素进行计数。
        - 返回一个字典，键为元素本身，值为出现次数。
        - 支持任意可哈希类型的元素（数字、字符串、元组等）。
        - 若存在不可哈希类型（如 list、dict），会跳过计数。
        - 出现异常时返回空字典。

    Args:
        序列 (List[Any]): 要统计的序列。

    Returns:
        Dict[Any, int]: 键为元素、值为出现次数的统计结果。
    """
    try:
        结果: Dict[Any, int] = {}
        for 元素 in 序列:
            try:
                结果[元素] = 结果.get(元素, 0) + 1
            except Exception:
                # 不可哈希类型无法用作字典键，直接跳过
                pass
        return 结果
    except Exception:
        return {}


if __name__ == "__main__":
    print("示例1 · 含有重复商品")
    print(统计_频率(["茶", "水", "茶"]))

    print("示例2 · 单个商品")
    print(统计_频率(["茶"]))

    print("示例3 · 空列表")
    print(统计_频率([]))

    print("示例4 · 元素本身也是列表")
    print(统计_频率([[1], [1]]))

    print("示例5 · 无效输入")
    print(统计_频率(None))

    print("示例6 · 应用场景：按货架整理商品登记")
    货架记录 = {"甲": ["杯", "杯", "盘"], "乙": ["碗", "筷"]}
    for 货架, 商品 in 货架记录.items():
        print(货架, "登记检查结果", 统计_频率(商品))
