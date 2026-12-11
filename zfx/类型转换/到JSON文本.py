import json
from typing import Any


def 到JSON文本(输入值: Any) -> str:
    """将 Python 数据转换为 JSON 格式文本。

    功能说明:
        - 将列表、字典、字符串、数字、布尔值和 None 转换为 JSON 文本。
        - JSON 中的字符串会统一使用双引号，适合写入文本、复制内容或提交接口。
        - 中文会保持原样，例如 ``["电脑"]``，不会转换成 ``\\u`` 编码。
        - 对 datetime 等 JSON 不直接支持的对象，会先转换为字符串后再写入 JSON。

    Args:
        输入值 (Any): 任意需要转换为 JSON 文本的数据。

    Returns:
        str: 转换成功时返回 JSON 格式文本；转换失败时返回空字符串 ``""``。
    """
    try:
        return json.dumps(输入值, ensure_ascii=False, default=str)
    except Exception:
        return ""


if __name__ == "__main__":
    print("===== 示例1：基础用法-列表转JSON文本 =====")
    数据 = ["PC", "PS5", "Xbox"]
    print("结果:", 到JSON文本(数据))

    print("\n===== 示例2：基础用法-字典转JSON文本 =====")
    数据 = {"名称": "电脑", "价格": 4999}
    print("结果:", 到JSON文本(数据))

    print("\n===== 示例3：边界情况-单个文本转JSON字符串 =====")
    数据 = "PC"
    print("结果:", 到JSON文本(数据))

    print("\n===== 示例4：边界情况-数字、布尔值和None =====")
    数据 = [100, True, None]
    print("结果:", 到JSON文本(数据))

    print("\n===== 示例5：应用场景-嵌套数据转JSON文本 =====")
    数据 = {"商品": {"名称": "游戏主机", "标签": ["新品", "现货"]}}
    print("结果:", 到JSON文本(数据))

    print("\n===== 示例6：应用场景-日期对象自动转字符串 =====")
    from datetime import datetime

    数据 = {"创建时间": datetime(2026, 8, 22, 10, 30)}
    print("结果:", 到JSON文本(数据))
