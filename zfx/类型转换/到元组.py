from collections.abc import Iterable
from typing import Any, Tuple


def 到元组(输入值: Any) -> Tuple[Any, ...]:
    """将输入值转换为元组。

    功能说明:
        - 这个函数用于把各种常见数据整理成元组 ``tuple``。
        - 如果输入本身是可迭代对象，就尽量把里面的成员展开后转成元组。
        - 如果输入不是可迭代对象，就把它当成一个整体，包装成单成员元组返回。

    Args:
        输入值 (Any): 任意需要转换的值。

    Returns:
        Tuple[Any, ...]: 成功时返回转换后的元组；失败时返回空元组 ``()``。
    """
    try:
        if isinstance(输入值, (str, bytes, bytearray)):
            return (输入值,)

        if isinstance(输入值, Iterable):
            return tuple(输入值)

        return (输入值,)
    except Exception:
        return ()


if __name__ == "__main__":
    print("===== 示例1：基础用法-列表转元组 =====")
    数据 = [1, 2, 3]
    print("结果:", 到元组(数据))

    print("\n===== 示例2：基础用法-集合转元组 =====")
    数据 = {"苹果", "香蕉"}
    print("结果:", 到元组(数据))

    print("\n===== 示例3：边界情况-字符串按整体处理 =====")
    数据 = "abc"
    print("结果:", 到元组(数据))

    print("\n===== 示例4：边界情况-None包装成单成员元组 =====")
    数据 = None
    print("结果:", 到元组(数据))

    print("\n===== 示例5：异常情况-生成器也能安全转换 =====")
    数据 = (i * 10 for i in range(3))
    print("结果:", 到元组(数据))

    print("\n===== 示例6：应用场景-把筛选条件整理成不可变参数组 =====")
    查询条件 = ["待付款", "今天", "华东区"]
    参数组 = 到元组(查询条件)
    print("结果:", 参数组)
