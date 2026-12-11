from typing import Any, List


def 验证_无空元素(序列: List[Any]) -> bool:
    """验证序列中是否不存在空元素。

    功能说明:
        - 判断序列中的每个元素是否为“非空”。
        - 以下情况视为“空”：
            · None
            · 空字符串 ""
            · 空列表 []
            · 空字典 {}
            · 空元组 ()
            · 空集合 set()
        - 数字 0 和布尔 False 不视为空。
        - 任意一个元素为空则返回 False。
        - 所有元素都非空则返回 True。
        - 遇到异常返回 False。

    Args:
        序列 (List[Any]): 需要验证的序列。

    Returns:
        bool: 若所有元素都非空返回 True，否则返回 False。
    """
    try:
        for 元素 in 序列:
            # 特别排除数字 zero 和 False（它们不是“空”，只是值为 False）
            if 元素 is None:
                return False

            if 元素 == "" or 元素 == [] or 元素 == {} or 元素 == () or 元素 == set():
                return False

        return True

    except Exception:
        return False


if __name__ == "__main__":
    print("示例1 · 空文本和空值")
    print(验证_无空元素(["茶", "", None]))

    print("示例2 · 零和布尔值")
    print(验证_无空元素([0, False, "0"]))

    print("示例3 · 空列表")
    print(验证_无空元素([]))

    print("示例4 · 只含空格的文本")
    print(验证_无空元素([" ", "a"]))

    print("示例5 · 缺少输入")
    print(验证_无空元素(None))

    print("示例6 · 应用场景：检查表格中各行的空白字段")
    表格 = {"第一行": ["杯", "蓝"], "第二行": ["盘", None]}
    for 行名, 字段 in 表格.items():
        print(行名, "空值处理结果", 验证_无空元素(字段))
