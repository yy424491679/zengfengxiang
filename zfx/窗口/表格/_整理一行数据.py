from __future__ import annotations
from typing import Any


def _整理一行数据(数据: Any, 列名列表: list[str]) -> list[str]:
    """根据列的顺序整理一条表格记录。

    功能说明:
        根据列的顺序整理一条表格记录，依次转换为字符串并补足缺失的列。

    Args:
        数据 (Any): 一行表格数据，可传字典、序列或单个值。
        列名列表 (list[str]): 控制结果列数和顺序的列名。

    Returns:
        list[str]: 各列的字符串值，缺列补空字符串，超过列数的部分截去。
    """
    列数 = len(列名列表)
    if isinstance(数据, dict):
        return [str(数据.get(列名, "")) for 列名 in 列名列表]
    if isinstance(数据, (list, tuple)):
        结果 = [str(值) for 值 in 数据[:列数]]
        if len(结果) < 列数:
            结果.extend([""] * (列数 - len(结果)))
        return 结果
    结果 = [str(数据)]
    if len(结果) < 列数:
        结果.extend([""] * (列数 - len(结果)))
    return 结果[:列数]


if __name__ == "__main__":
    # 示例1：查看常规结果
    print(_整理一行数据({"姓名":"王明"}, ["姓名","编号"]))

    # 示例2：换一种合法写法
    print(_整理一行数据([7,"铅笔"], ["编号","名称"]))

    # 示例3：检查另一组输入
    print(_整理一行数据([7], ["编号","名称"]))

    # 示例4：检查边界值
    print(_整理一行数据([], []))

    # 示例5：检查特殊输入
    print(_整理一行数据(None, ["备注"]))

    # 示例6：应用场景，整理界面配置
    列名 = ["编号","数量"]
    for 行 in [{"数量":3,"编号":"A"}, ["B", 5]]:
        print(dict(zip(列名, _整理一行数据(行, 列名))))
