from collections.abc import Iterable
from typing import Any, Set


def 到集合(输入值: Any) -> Set[Any]:
    """将输入值转换为集合。

    功能说明:
        - 这个函数用于把输入值整理成集合 ``set``，方便去重或做成员判断。
        - 如果输入是可迭代对象，就会把里面的成员收集进集合，自动去掉重复项。
        - 如果输入不是可迭代对象，就把它当成一个整体，包装成只含一个成员的集合返回。

    Args:
        输入值 (Any): 任意需要转换的值。

    Returns:
        Set[Any]: 成功时返回集合；失败时返回空集合 ``set()``。
    """
    try:
        if isinstance(输入值, (str, bytes, bytearray)):
            return {输入值}

        if isinstance(输入值, Iterable):
            return set(输入值)

        return {输入值}
    except Exception:
        return set()


if __name__ == "__main__":
    print("===== 示例1：基础用法-列表转集合并去重 =====")
    数据 = [1, 2, 2, 3, 3, 3]
    print("结果:", 到集合(数据))

    print("\n===== 示例2：基础用法-元组转集合 =====")
    数据 = ("a", "b", "a")
    print("结果:", 到集合(数据))

    print("\n===== 示例3：边界情况-字符串按整体处理 =====")
    数据 = "abc"
    print("结果:", 到集合(数据))

    print("\n===== 示例4：边界情况-数字包装成单成员集合 =====")
    数据 = 100
    print("结果:", 到集合(数据))

    print("\n===== 示例5：异常情况-字典会转换为键集合 =====")
    数据 = {"姓名": "张三", "年龄": 18}
    print("结果:", 到集合(数据))

    print("\n===== 示例6：应用场景-快速统计不重复标签 =====")
    标签列表 = ["热卖", "新品", "热卖", "包邮", "新品"]
    唯一标签 = 到集合(标签列表)
    print("结果:", 唯一标签)
