# 保留旧版脚本可以从本模块导入的辅助名称。
import json
import re
import re as _re
from typing import Any, Dict, List, Union
from typing import Any as _Any, List as _List

if __package__:
    from ._兼容文本数据查找 import _兼容文本数据查找 as 文本数据查找
else:
    from pathlib import Path
    from runpy import run_path

    文本数据查找 = run_path(str(Path(__file__).with_name("_兼容文本数据查找.py")))["_兼容文本数据查找"]


def 文本数据查找_保留键(
    数据对象: Union[dict, list, str, bytes],
    层级路径: str,
    键: str,
    值: Any,
    保留键列表: List[str] | None = None,
    *,
    自动类型识别: bool = True,
) -> List[dict]:
    """在指定层级路径下查找满足“键==值”的字典，可选择性保留指定字段。

    功能说明:
        这是 `文本数据查找` 的增强版。

        1. 先利用旧函数找到所有匹配字典。
        2. 若 `保留键列表` 为 None 或 空列表：
               → 返回“整个字典”，不做任何字段过滤。
        3. 若 `保留键列表` 非空：
               → 只保留列表中存在的键，形成更精简的结构。

    Args:
        数据对象 (Union[dict, list, str, bytes]): dict/list/JSON 字符串/bytes。
        层级路径 (str): 与老函数一致，例如 "data.第一层.第二层"。
        键 (str): 匹配的键名。
        值 (Any): 匹配的目标值。
        保留键列表 (List[str] | None): 需要保留的键名列表；为空则保留全部字段。
        自动类型识别 (bool): 同 `文本数据查找`。

    Returns:
        List[dict]: 匹配后的字典列表（可能是全量，也可能是过滤后的）。
    """
    try:
        # 用旧函数拿到完整结果
        原始结果 = 文本数据查找(
            数据对象=数据对象,
            层级路径=层级路径,
            键=键,
            值=值,
            自动类型识别=自动类型识别,
        )

        # 情况 1：保留键列表为空 → 保持原样
        if not 保留键列表:
            return 原始结果

        # 情况 2：正常过滤
        if not isinstance(保留键列表, (list, tuple, set)):
            return []  # 输入不合法的兜底策略

        保留键列表 = [str(k) for k in 保留键列表]

        精简结果: List[dict] = []
        for 项 in 原始结果:
            if not isinstance(项, dict):
                continue
            子字典 = {k: 项[k] for k in 保留键列表 if k in 项}
            精简结果.append(子字典)

        return 精简结果
    except Exception:
        # 任何异常：绝对不往外抛，直接返回空列表
        return []


if __name__ == "__main__":
    print("示例1 · 筛选订单记录")
    print(文本数据查找_保留键({"订单": [{"号": "A", "数量": 5, "状态": "完成"}, {"号": "B", "数量": 2, "状态": "等待"}]}, "订单", "状态", "完成", ["号"]))

    print("示例2 · 空对象")
    print(文本数据查找_保留键({}, "$", "状态", "完成", ["号"]))

    print("示例3 · 找不到父路径")
    print(文本数据查找_保留键({"订单": [{"号": "A", "数量": 5, "状态": "完成"}, {"号": "B", "数量": 2, "状态": "等待"}]}, "无此路径", "状态", "完成", ["号"]))

    print("示例4 · 没有满足条件的值")
    print(文本数据查找_保留键({"订单": [{"号": "A", "数量": 5, "状态": "完成"}, {"号": "B", "数量": 2, "状态": "等待"}]}, "订单", "状态", "已取消", ["号"]))

    print("示例5 · 损坏的 JSON")
    print(文本数据查找_保留键('{"损坏"', "$", "状态", "完成", ["号"]))

    print("示例6 · 应用场景：生成已满足条件的订单编号清单")
    响应 = {"订单": [{"号": "A", "数量": 5, "状态": "完成"}, {"号": "B", "数量": 2, "状态": "等待"}]}
    符合条件 = 文本数据查找_保留键(响应, "订单", "状态", "完成", ["号"])
    print("符合条件的订单", [记录["号"] for 记录 in 符合条件])
