from typing import Any, List


def 反转(序列: List[Any]) -> List[Any]:
    """反转序列中的元素顺序。

    功能说明:
        - 使用切片操作实现反转，不修改原序列。
        - 如果出现异常，返回空列表。

    Args:
        序列 (List[Any]): 要反转的列表。

    Returns:
        List[Any]: 反转后的新列表。如果出现异常，返回空列表。
    """
    try:
        return 序列[::-1]
    except Exception:
        return []


if __name__ == "__main__":
    print("示例1 · 包含四个位置")
    print(反转(["甲", "乙", "丙", "丁"]))

    print("示例2 · 只有一个位置")
    print(反转(["甲"]))

    print("示例3 · 空列表")
    print(反转([]))

    print("示例4 · 重复元素也占位置")
    print(反转([1, 1, 2]))

    print("示例5 · 缺少列表")
    print(反转(None))

    print("示例6 · 应用场景：整理两组按时间记录的样本")
    分组 = {"上午": ["08:00", "09:00", "10:00"], "下午": ["14:00", "15:00"]}
    for 时段, 时间点 in 分组.items():
        print(时段, 反转(时间点))
