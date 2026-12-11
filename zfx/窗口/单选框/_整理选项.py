from __future__ import annotations
from typing import Any, Tuple


def _整理选项(选项: Any) -> Tuple[str, str]:
    """把一个单选项转换成一对文本。

    功能说明:
        把一个单选项转换成一对文本，分别用作界面标签和选中后的值。

    Args:
        选项 (Any): 单项内容，可以分别提供显示文字与选中值。

    Returns:
        tuple[str, str]: 依次为显示文字和选中值，两个元素都转为字符串。
    """
    if isinstance(选项, dict):
        文本 = 选项.get("文本", 选项.get("text", 选项.get("名称", "")))
        值 = 选项.get("值", 选项.get("value", 文本))
        return str(文本), str(值)
    if isinstance(选项, (tuple, list)) and len(选项) >= 2:
        return str(选项[0]), str(选项[1])
    return str(选项), str(选项)


if __name__ == "__main__":
    # 示例1：查看常规结果
    print(_整理选项("上午"))

    # 示例2：换一种合法写法
    print(_整理选项(("上午班", "AM")))

    # 示例3：检查另一组输入
    print(_整理选项({"文本":"下午班","值":"PM"}))

    # 示例4：检查边界值
    print(_整理选项(""))

    # 示例5：检查特殊输入
    print(_整理选项({"名称":"夜班"}))

    # 示例6：应用场景，整理界面配置
    选项表 = [_整理选项(条目) for 条目 in [("上午班","AM"),("下午班","PM")]]
    print(dict(选项表))
