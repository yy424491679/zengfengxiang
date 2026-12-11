from __future__ import annotations
from typing import Any


def _规范化显示方式(显示方式: Any) -> str:
    """将背景图的显示方式整理为居中、左上或拉伸。

    功能说明:
        将背景图的显示方式整理为居中、左上或拉伸，供布局代码使用。

    Args:
        显示方式 (Any): 背景图的布局方式，例如“居中”“左上”或“拉伸”。

    Returns:
        str: 返回“居中”“左上”或“拉伸”。未知输入按“拉伸”处理。
    """
    文本 = str(显示方式).strip()
    if 文本 in {"居中", "原图居中", "center"}:
        return "居中"
    if 文本 in {"左上", "原图", "默认", "nw", "top-left"}:
        return "左上"
    return "拉伸"


if __name__ == "__main__":
    # 示例1：查看常规结果
    print(_规范化显示方式("居中"))

    # 示例2：换一种合法写法
    print(_规范化显示方式("top-left"))

    # 示例3：检查另一组输入
    print(_规范化显示方式("center"))

    # 示例4：检查边界值
    print(_规范化显示方式(""))

    # 示例5：检查特殊输入
    print(_规范化显示方式(None))

    # 示例6：应用场景，整理界面配置
    设置 = {"封面":"center", "首页":"拉伸"}
    print({页: _规范化显示方式(模式) for 页, 模式 in 设置.items()})
