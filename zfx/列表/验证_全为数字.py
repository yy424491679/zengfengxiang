from typing import Any, List


def 验证_全为数字(序列: List[Any]) -> bool:
    """验证序列中的所有元素是否都是数字。

    功能说明:
        - 判断序列中每个元素是否属于数字类型（int、float）。
        - 只要出现一个非数字，整体返回 False。
        - 所有元素都是数字则返回 True。
        - bool 类型不视为数字（避免 True/False 被当成 1/0）。
        - 遇到异常也返回 False。

    Args:
        序列 (List[Any]): 需要验证的序列。

    Returns:
        bool: 若全部为数字返回 True，否则返回 False。
    """
    try:
        for 元素 in 序列:
            if isinstance(元素, bool):
                return False

            if not isinstance(元素, (int, float)):
                return False

        return True

    except Exception:
        return False


if __name__ == "__main__":
    print("示例1 · 同类整数")
    print(验证_全为数字([1, 2, 3]))

    print("示例2 · 整数与小数")
    print(验证_全为数字([2, 3.5]))

    print("示例3 · 空列表")
    print(验证_全为数字([]))

    print("示例4 · 混有数字文本")
    print(验证_全为数字([1, "2"]))

    print("示例5 · 缺少列表")
    print(验证_全为数字(None))

    print("示例6 · 应用场景：批量检查导入表格的字段类型")
    列数据 = {"数量": [1, 2, 3], "单价": [3.0, "未知", 5.0]}
    for 列名, 值 in 列数据.items():
        print(列名, "检查结果", 验证_全为数字(值))
