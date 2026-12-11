from typing import Any, Dict, List


def 到字典(
    键名: str,
    值列表: List[Any]
) -> Dict[str, List[Any]]:
    """将给定列表作为值，按指定键名封装为字典。

    功能说明:
        - 接收一个键名和一个列表；
        - 返回结构为 {键名: 列表} 的字典；
        - 若键名不是字符串，或值不是列表，返回空字典；
        - 不修改原列表；
        - 不抛异常、不打印日志，适合作为底层通用工具函数。

    Args:
        键名 (str): 字典的键名。
        值列表 (List[Any]): 作为字典值的列表。

    Returns:
        Dict[str, List[Any]]: 成功：{键名: 值列表}
            - 失败：{}
    """
    try:
        if not isinstance(键名, str):
            return {}

        if not isinstance(值列表, list):
            return {}

        return {键名: 值列表}
    except Exception:
        return {}


if __name__ == "__main__":
    print("示例1 · 给列表命名")
    print(到字典("名字", ["小林", "小周"]))

    print("示例2 · 空值列表")
    print(到字典("空组", []))

    print("示例3 · 仅含零")
    print(到字典("分数", [0]))

    print("示例4 · 键名为空")
    print(到字典("", [1, 2]))

    print("示例5 · 值列表缺失")
    print(到字典("名字", None))

    print("示例6 · 应用场景：按部门组装备份数据")
    输出 = {}
    for 部门, 名单 in [("销售", ["小张"]), ("客服", ["小李", "小周"])]:
        输出.update(到字典(部门, 名单))
    print(输出)
