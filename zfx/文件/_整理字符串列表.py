from __future__ import annotations
from typing import Iterable


def _整理字符串列表(值: str | Iterable[str] | None) -> list[str]:
    """功能说明:
        将单个名称或一组名称整理为列表，去掉首尾空格并忽略空名称。

    """
    if 值 is None:
        return []
    if isinstance(值, str):
        值 = 值.strip()
        return [值] if 值 else []

    结果: list[str] = []
    for 项目 in 值:
        文本 = str(项目).strip()
        if 文本:
            结果.append(文本)
    return 结果


if __name__ == "__main__":
    print("示例1：单个名称")
    print(_整理字符串列表("json"))

    print("示例2：一组名称")
    print(_整理字符串列表(["json", "csv"]))

    print("示例3：自动去除空格")
    print(_整理字符串列表(["  csv  ", " "]))

    print("示例4：允许空列表")
    print(_整理字符串列表([]))

    print("示例5：没有指定名称")
    print(_整理字符串列表(None))

    print("示例6：应用场景：整理配置文件中的隐藏导入")
    名称 = " json , , csv ".split(",")
    print(_整理字符串列表(名称))
