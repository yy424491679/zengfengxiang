from collections.abc import Iterable
from typing import Any, List


def 到列表(输入值: Any) -> List[Any]:
    """将输入值转换为列表。

    功能说明:
        - 这个函数用于把各种输入值整理成列表 ``list``。
        - 如果输入是可迭代对象，就把里面的成员展开后组成新列表。
        - 如果输入不是可迭代对象，就把它当成一个整体，放进单成员列表里返回。

    Args:
        输入值 (Any): 任意需要转换的值。

    Returns:
        List[Any]: 成功时返回转换后的列表；失败时返回空列表 ``[]``。
    """
    try:
        if isinstance(输入值, (str, bytes, bytearray)):
            return [输入值]

        if isinstance(输入值, Iterable):
            return list(输入值)

        return [输入值]
    except Exception:
        return []


if __name__ == "__main__":
    print("===== 示例1：基础用法-元组转列表 =====")
    数据 = (1, 2, 3)
    print("结果:", 到列表(数据))

    print("\n===== 示例2：基础用法-range转列表 =====")
    数据 = range(5)
    print("结果:", 到列表(数据))

    print("\n===== 示例3：边界情况-字符串按整体处理 =====")
    数据 = "abc"
    print("结果:", 到列表(数据))

    print("\n===== 示例4：边界情况-数字包装成单成员列表 =====")
    数据 = 99
    print("结果:", 到列表(数据))

    print("\n===== 示例5：异常情况-字典会转换为键列表 =====")
    数据 = {"姓名": "张三", "年龄": 18}
    print("结果:", 到列表(数据))

    print("\n===== 示例6：应用场景-把批量任务统一整理成列表 =====")
    待处理任务 = ("下载报表", "整理数据", "发送邮件")
    任务列表 = 到列表(待处理任务)
    print("结果:", 任务列表)
