from typing import Any, List, Tuple


def 成员合并(序列: List[Any], 连接符号: str) -> Tuple[str, bool]:
    """将序列中的每个元素转换为字符串，并使用指定的连接符号连接。

    功能说明:
        - 所有元素会先转换为字符串。
        - 成功返回 (合并字符串, True)，失败返回 ("", False)。

    Args:
        序列 (List[Any]): 包含元素的序列。
        连接符号 (str): 用于连接元素的字符串。

    Returns:
        Tuple[str, bool]: 合并字符串 (str): 失败时为空字符串。
            - 成功 (bool): 成功返回 True，失败返回 False。
    """
    try:
        return 连接符号.join(str(元素) for 元素 in 序列), True
    except Exception:
        return "", False


if __name__ == "__main__":
    print("示例1 · 合并文本")
    print(成员合并(["甲", "乙"], "、"))

    print("示例2 · 没有成员")
    print(成员合并([], ","))

    print("示例3 · 只有一个成员")
    print(成员合并(["唯一"], "/"))

    print("示例4 · 混合文本与整数")
    print(成员合并(["编号", 7], "-"))

    print("示例5 · 缺少列表")
    print(成员合并(None, ","))

    print("示例6 · 应用场景：拼装订单的展示编号")
    订单 = {"地区": "沪", "年份": 2026, "流水号": "003"}
    展示编号, 成功 = 成员合并([订单["地区"], 订单["年份"], 订单["流水号"]], "-")
    print("订单编号", 展示编号)
