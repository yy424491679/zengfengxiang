import json
from collections.abc import Iterable
from typing import Any


def 到JSON列表文本(输入值: Any) -> str:
    """将输入值整理为 JSON 列表格式的文本。

    功能说明:
        - 普通文本、数字、字典等单个值会包装为 JSON 列表，例如 ``"PC"`` 转为 ``["PC"]``。
        - 列表会保持原有成员结构，例如 ``["PC", "PS5"]`` 转为 ``["PC", "PS5"]``。
        - 元组、集合、range 和生成器等可迭代对象会展开为 JSON 列表。
        - 返回值是字符串，可直接用于写入 MySQL 的 JSON 或文本字段。
        - 中文会保持原样，字符串成员会使用 JSON 标准的双引号。

    Args:
        输入值 (Any): 需要转换为 JSON 列表文本的数据。

    Returns:
        str: 转换成功时返回 JSON 列表文本；转换失败时返回空字符串 ``""``。
    """
    try:
        if isinstance(输入值, list):
            列表数据 = 输入值
        elif isinstance(输入值, (str, bytes, bytearray, dict)):
            列表数据 = [输入值]
        elif isinstance(输入值, Iterable):
            列表数据 = list(输入值)
        else:
            列表数据 = [输入值]

        return json.dumps(列表数据, ensure_ascii=False, default=str)
    except Exception:
        return ""


if __name__ == "__main__":
    print("===== 示例1：单个文本转JSON列表文本 =====")
    数据 = "PC"
    print("结果:", 到JSON列表文本(数据))

    print("\n===== 示例2：单个数字转JSON列表文本 =====")
    数据 = 10086
    print("结果:", 到JSON列表文本(数据))

    print("\n===== 示例3：原列表转JSON列表文本 =====")
    数据 = ["PC", "PS5", "Xbox"]
    print("结果:", 到JSON列表文本(数据))

    print("\n===== 示例4：元组转JSON列表文本 =====")
    数据 = ("北京", "上海", "广州")
    print("结果:", 到JSON列表文本(数据))

    print("\n===== 示例5：字典作为单个成员保存 =====")
    数据 = {"名称": "电脑", "价格": 4999}
    print("结果:", 到JSON列表文本(数据))

    print("\n===== 示例6：MySQL字段写入场景 =====")
    平台 = "PC"
    写入值 = 到JSON列表文本(平台)
    print("可写入MySQL的值:", 写入值)
