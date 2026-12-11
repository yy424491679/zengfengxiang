import re


def 去除符号(文本):
    """删除文本中的符号字符，保留字母、数字、汉字和空白。

    功能说明:
        保留 Unicode 单词字符及空白，去掉不属于这两类的字符。

    Args:
        文本 (str): 传入要处理的字符串。

    Returns:
        str | Literal[False]: 返回处理后的文本。失败返回 False。
    """
    try:
        if not isinstance(文本, str):
            return False
        return re.sub(r"[^\w\s]", "", 文本, flags=re.UNICODE)
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：删除英文符号 =====")
    print("结果:", 去除符号("Hello! 123-ABC"))
    print("\n===== 示例2：删除中文标点 =====")
    print("结果:", 去除符号("你好，世界！"))
    print("\n===== 示例3：保留空格和换行 =====")
    print("结果:", repr(去除符号("A-B\nC_D")))
    print("\n===== 示例4：没有符号 =====")
    print("结果:", 去除符号("ABC123你好"))
    print("\n===== 示例5：只包含符号 =====")
    print("结果:", repr(去除符号("!@#$")))
    print("\n===== 示例6：参数异常 =====")
    print("结果:", 去除符号(None))

    # 示例7：应用场景，生成可比较的产品名
    原始名称 = ["游戏·手柄", "游戏手柄", "无线-耳机"]
    索引 = {去除符号(名称): 名称 for 名称 in 原始名称}
    print(索引.get("游戏手柄"))
