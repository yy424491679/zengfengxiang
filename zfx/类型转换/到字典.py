import ast
import json
from typing import Any, Dict


def 到字典(输入值: Any) -> tuple[bool, Dict[Any, Any]]:
    """将字典格式字符串转换为字典。

    功能说明:
        - 支持标准 JSON 对象字符串。
        - 支持 Python 字典字面量字符串，包括单引号、True、False 和 None。
        - 输入本身是字典时，返回一个新的字典副本。
        - 输入无效或字符串内容不是字典时，返回失败状态，不抛出转换异常。

    Args:
        输入值 (Any): 字典格式字符串，或原生字典。

    Returns:
        tuple[bool, Dict[Any, Any]]: ``(是否成功, 字典数据)``。成功时返回 ``(True, 字典)``，
            失败时返回 ``(False, {})``。
    """
    if isinstance(输入值, dict):
        return True, dict(输入值)

    if not isinstance(输入值, str):
        return False, {}

    文本 = 输入值.strip()
    if not 文本:
        return False, {}

    try:
        解析结果 = json.loads(文本)
    except json.JSONDecodeError:
        try:
            解析结果 = ast.literal_eval(文本)
        except (ValueError, SyntaxError, TypeError, RecursionError):
            return False, {}

    if not isinstance(解析结果, dict):
        return False, {}

    return True, 解析结果


if __name__ == "__main__":
    print("===== 示例1：原字典 =====")
    数据 = {"姓名": "张三", "年龄": 18}
    是否成功, 字典数据 = 到字典(数据)
    print("是否成功:", 是否成功, "字典数据:", 字典数据)

    print("\n===== 示例2：Python字典字符串 =====")
    数据 = "{'productId': '9NJ6F163VF8C', '是否可赠送': True}"
    是否成功, 字典数据 = 到字典(数据)
    print("是否成功:", 是否成功, "字典数据:", 字典数据)

    print("\n===== 示例3：标准JSON字符串 =====")
    数据 = '{"productId": "9NJ6F163VF8C", "isGift": true}'
    是否成功, 字典数据 = 到字典(数据)
    print("是否成功:", 是否成功, "字典数据:", 字典数据)

    print("\n===== 示例4：转换失败 =====")
    是否成功, 字典数据 = 到字典("hello")
    print("是否成功:", 是否成功, "字典数据:", 字典数据)

    print("\n===== 示例5：空字典字符串 =====")
    是否成功, 字典数据 = 到字典("{}")
    print("是否成功:", 是否成功, "字典数据:", 字典数据)

    print("\n===== 示例6：JSON内容不是字典 =====")
    是否成功, 字典数据 = 到字典('["a", "b", "c"]')
    print("是否成功:", 是否成功, "字典数据:", 字典数据)

    print("示例7 · 应用场景：读取一批表单配置")
    配置行 = ['{"项目": "前台", "份数": 2}', '格式不正确']
    for 行 in 配置行:
        成功, 配置 = 到字典(行)
        if 成功:
            print(配置["项目"], "需要", 配置["份数"], "份")
        else:
            print("跳过无效配置")
