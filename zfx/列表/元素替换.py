from typing import Any, List


def 元素替换(序列: List[Any], 旧元素: Any, 新元素: Any) -> List[Any]:
    """将序列中的指定元素替换为新元素。

    功能说明:
        - 使用列表推导式生成新列表，不会修改原序列。
        - 替换规则基于等号比较。

    Args:
        序列 (List[Any]): 要处理的列表。
        旧元素 (Any): 需要被替换的元素。
        新元素 (Any): 用于替换的元素。

    Returns:
        List[Any]: 替换后的新列表。如果出现异常，返回空列表。
    """
    try:
        return [新元素 if x == 旧元素 else x for x in 序列]
    except TypeError:
        # 传入了不可迭代对象
        return []
    except Exception:
        # 捕获极少见的边界错误
        return []


if __name__ == "__main__":
    print("示例1 · 替换匹配值")
    print(元素替换(["等候", "完成"], "等候", "排队"))

    print("示例2 · 空列表")
    print(元素替换([], "旧", "新"))

    print("示例3 · 找不到旧值")
    print(元素替换(["新"], "旧", "新"))

    print("示例4 · 替换多个位置")
    print(元素替换([1, 1], 1, 0))

    print("示例5 · 缺少输入")
    print(元素替换(None, "旧", "新"))

    print("示例6 · 应用场景：统一两份任务表中的状态")
    小组任务 = {"甲组": ["等待", "完成"], "乙组": ["等待", "等待"]}
    for 小组, 状态 in 小组任务.items():
        print(小组, 元素替换(状态, "等待", "待处理"))
