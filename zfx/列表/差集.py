from typing import Any, List, Tuple


def 差集(序列1: List[Any], 序列2: List[Any]) -> Tuple[List[Any], bool]:
    """获取两个序列的差集（序列1 - 序列2，顺序稳定）。

    功能说明:
        - 返回仅存在于序列1，且不在序列2中的元素。
        - 顺序保持与序列1一致。
        - 不修改原序列。

    Args:
        序列1 (List[Any]): 基础序列。
        序列2 (List[Any]): 需要排除的序列。

    Returns:
        Tuple[List[Any], bool]: list: 差集后的新序列。失败则为空列表。
            - bool: 成功返回 True，失败返回 False。
    """
    try:
        排除 = set(序列2)
        结果 = [元素 for 元素 in 序列1 if 元素 not in 排除]
        return 结果, True
    except Exception:
        return [], False


if __name__ == "__main__":
    print("示例1 · 两张名单共享一项")
    print(差集([1, 2], [2, 3]))

    print("示例2 · 左侧名单为空")
    print(差集([], [1]))

    print("示例3 · 存在重复元素")
    print(差集([1, 1], [1]))

    print("示例4 · 右侧名单为空")
    print(差集([1], []))

    print("示例5 · 缺少输入名单")
    print(差集(None, [1]))

    print("示例6 · 应用场景：比较两天的到场名单")
    周一 = ["小周", "小李", "小林"]
    周二 = ["小李", "小张"]
    结果, 成功 = 差集(周一, 周二)
    print("处理后的名单", 结果, "共", len(结果), "项")
