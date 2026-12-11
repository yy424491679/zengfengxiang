from typing import Any, List


def 去除空元素(序列: List[Any]) -> List[Any]:
    """去除序列中的空元素。

    功能说明:
        - 移除所有在布尔上下文中为 False 的元素（如空字符串、0、None、空列表等）。
        - 不修改原序列。
        - 如果出现异常，返回空列表。

    Args:
        序列 (List[Any]): 要处理的列表。

    Returns:
        List[Any]: 去除空元素后的新列表。如果出现异常，返回空列表。
    """
    try:
        return [x for x in 序列 if x]
    except Exception:
        return []


if __name__ == "__main__":
    print("示例1 · 空文本和空值")
    print(去除空元素(["茶", "", None]))

    print("示例2 · 零和布尔值")
    print(去除空元素([0, False, "0"]))

    print("示例3 · 空列表")
    print(去除空元素([]))

    print("示例4 · 只含空格的文本")
    print(去除空元素([" ", "a"]))

    print("示例5 · 缺少输入")
    print(去除空元素(None))

    print("示例6 · 应用场景：检查表格中各行的空白字段")
    表格 = {"第一行": ["杯", "蓝"], "第二行": ["盘", None]}
    for 行名, 字段 in 表格.items():
        print(行名, "空值处理结果", 去除空元素(字段))
