import re


def 去除符号(文本):
    """删除文本中的符号字符，保留字母、数字、汉字和空白。"""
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
