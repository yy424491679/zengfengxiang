from typing import Any, List


def 去除前后空格(序列: List[Any]) -> List[Any]:
    """去除序列中每个字符串元素的前后空格。

    功能说明:
        - 对字符串元素执行 strip() 操作。
        - 非字符串元素保持原样。
        - 如果出现异常，返回空列表。
        - 不会修改原序列，返回新的列表。

    Args:
        序列 (List[Any]): 要处理的列表。

    Returns:
        List[Any]: 去除前后空格后的新列表。如果出现异常，返回空列表。
    """
    try:
        return [元素.strip() if isinstance(元素, str) else 元素 for 元素 in 序列]
    except Exception:
        return []


if __name__ == "__main__":
    print("示例1 · 清理多个文本")
    print(去除前后空格([" 茶 ", " 水"]))

    print("示例2 · 只含空格")
    print(去除前后空格(["   "]))

    print("示例3 · 空列表")
    print(去除前后空格([]))

    print("示例4 · 混有非文本元素")
    print(去除前后空格([" 牛 奶 ", 2]))

    print("示例5 · 缺少输入")
    print(去除前后空格(None))

    print("示例6 · 应用场景：整理从表格复制的列名")
    标题行 = [" 姓名 ", " 邮箱", " 部门 "]
    清理后 = 去除前后空格(标题行)
    print("可用于匹配的字段", "、".join(清理后))
