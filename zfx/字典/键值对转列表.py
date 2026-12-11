from typing import Any, Dict, List, Tuple

def 键值对转列表(数据: Dict[str, Any]) -> List[Tuple[str, Any]]:
    """将字典中的所有键值对转换为列表形式返回。

    功能说明:
        - 这个函数用于将字典中的所有键值对转换为列表形式返回。
        - 它会把原始字典整理成更容易继续使用的结果，适合做数据预处理。
        - 当输入不符合要求时，函数会返回空列表或约定结果，适合直接接到后续代码里继续处理。

    Args:
        数据 (Dict[str, Any]): 用于提取键值对的字典对象。

    Returns:
        List[Tuple[str, Any]]: 成功：包含所有键值对的列表；
            - 失败：空列表。
    """
    try:
        if not isinstance(数据, dict):
            return []

        return [(str(键), 值) for 键, 值 in 数据.items()]
    except Exception:
        return []


if __name__ == "__main__":
    print("===== 示例1：基础用法 =====")
    数据 = {"名称": "zfx", "年龄": 18, "城市": "上海"}
    print("结果:", 键值对转列表(数据))
    print("数据:", 数据)

    print("\n===== 示例2：常见变体 =====")
    数据 = {"name": "zfx", "phone": None, "items": [1, 2]}
    print("结果:", 键值对转列表(数据))
    print("数据:", 数据)

    print("\n===== 示例3：边界情况 =====")
    数据 = {}
    print("结果:", 键值对转列表(数据))
    print("数据:", 数据)

    print("\n===== 示例4：异常情况 =====")
    数据 = []
    print("结果:", 键值对转列表(数据))
    print("数据:", 数据)

    print("\n===== 示例5：特殊值情况 =====")
    数据 = {"名称": "", "备注": None, "标签": []}
    print("结果:", 键值对转列表(数据))
    print("数据:", 数据)

    print("\n===== 示例6：应用场景-整理业务字典 =====")
    数据 = {"订单号": "A001", "状态": "待发货", "数量": 3}
    print("结果:", 键值对转列表(数据))
    print("数据:", 数据)
