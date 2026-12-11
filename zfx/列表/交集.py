from typing import Any, List


def 交集(列表1: List[Any], 列表2: List[Any]) -> List[Any]:
    """获取两个列表的交集（两个列表都包含的元素）。

    功能说明:
        - 使用集合提高查找性能，但最终结果顺序保持与列表1一致。
        - 如果输入包含不可哈希对象，交集检查会退化为线性比较。

    Args:
        列表1 (List[Any]): 第一个列表。
        列表2 (List[Any]): 第二个列表。

    Returns:
        List[Any]: 包含两个列表中共同元素的列表。如果出现不可预期的异常，返回空列表。
    """
    try:
        try:
            # 优先使用集合（高性能路径）
            集合2 = set(列表2)
            return [元素 for 元素 in 列表1 if 元素 in 集合2]
        except TypeError:
            # 列表含不可哈希元素 → 退化为线性比较（低性能但正确）
            return [元素 for 元素 in 列表1 if 元素 in 列表2]
    except Exception:
        return []


if __name__ == "__main__":
    print("示例1 · 两张名单共享一项")
    print(交集([1, 2], [2, 3]))

    print("示例2 · 左侧名单为空")
    print(交集([], [1]))

    print("示例3 · 存在重复元素")
    print(交集([1, 1], [1]))

    print("示例4 · 右侧名单为空")
    print(交集([1], []))

    print("示例5 · 缺少输入名单")
    print(交集(None, [1]))

    print("示例6 · 应用场景：比较两天的到场名单")
    周一 = ["小周", "小李", "小林"]
    周二 = ["小李", "小张"]
    结果 = 交集(周一, 周二)
    print("处理后的名单", 结果, "共", len(结果), "项")
