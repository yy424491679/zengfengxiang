from typing import Any, List, Tuple


def 对称差集(序列1: List[Any], 序列2: List[Any]) -> Tuple[List[Any], bool]:
    """获取两个序列的对称差集（顺序稳定）。

    功能说明:
        - 返回只出现在任意一个序列中、但不能同时出现于两个序列的元素。
        - 顺序保持：先序列1的顺序，再序列2的顺序。
        - 不修改原序列。

    Args:
        序列1 (List[Any]): 第一个序列。
        序列2 (List[Any]): 第二个序列。

    Returns:
        Tuple[List[Any], bool]: list: 对称差集的新序列；失败则为空列表。
            - bool: 成功返回 True，失败返回 False。
    """
    try:
        集合1 = set(序列1)
        集合2 = set(序列2)

        # 对称差 = (只在序列1中) + (只在序列2中)
        结果 = []

        for 元素 in 序列1:
            if 元素 not in 集合2:
                结果.append(元素)

        for 元素 in 序列2:
            if 元素 not in 集合1:
                结果.append(元素)

        return 结果, True
    except Exception:
        return [], False


if __name__ == "__main__":
    print("示例1 · 两张名单共享一项")
    print(对称差集([1, 2], [2, 3]))

    print("示例2 · 左侧名单为空")
    print(对称差集([], [1]))

    print("示例3 · 存在重复元素")
    print(对称差集([1, 1], [1]))

    print("示例4 · 右侧名单为空")
    print(对称差集([1], []))

    print("示例5 · 缺少输入名单")
    print(对称差集(None, [1]))

    print("示例6 · 应用场景：比较两天的到场名单")
    周一 = ["小周", "小李", "小林"]
    周二 = ["小李", "小张"]
    结果, 成功 = 对称差集(周一, 周二)
    print("处理后的名单", 结果, "共", len(结果), "项")
