from __future__ import annotations
from typing import Any, List


def _整理列名列表(列名列表: Any) -> List[str]:
    """把表格列名转换为文本列表。

    功能说明:
        把表格列名转换为文本列表，供创建表格和按列写入数据使用。

    Args:
        列名列表 (Any): 控制结果列数和顺序的列名。

    Returns:
        list[str]: 去掉空名称后的字符串列表，无法遍历时返回空列表。
    """
    if isinstance(列名列表, (str, bytes)):
        return [str(列名列表)]
    try:
        return [str(列名) for 列名 in 列名列表 if str(列名) != ""]
    except Exception:
        return []


if __name__ == "__main__":
    # 示例1：查看常规结果
    print(_整理列名列表(["编号","姓名"]))

    # 示例2：换一种合法写法
    print(_整理列名列表(("编号","数量")))

    # 示例3：检查另一组输入
    print(_整理列名列表(["", "标题"]))

    # 示例4：检查边界值
    print(_整理列名列表([]))

    # 示例5：检查特殊输入
    print(_整理列名列表(None))

    # 示例6：应用场景，整理界面配置
    原始列 = ["订单号", "", "数量", 2026]
    列名 = _整理列名列表(原始列)
    print(dict.fromkeys(列名, ""))
