def 去除尾空(文本):
    """去除文本结尾处的空白字符。

    功能说明:
        - 这个函数用于去掉文本末尾的空格、制表符、换行符等空白字符。
        - 只处理文本结尾，不会影响文本开头和中间的内容。
        - 常用于清理用户输入、接口返回值、复制粘贴后的多余尾部空白。
        - 输入不是字符串时返回 False。

    Args:
        文本 (str): 要处理的文本。

    Returns:
        str | Literal[False]: 成功时返回去除尾部空白后的文本；失败时返回 False。
    """
    if not isinstance(文本, str):
        return False

    return 文本.rstrip()


if __name__ == "__main__":
    print("===== 示例1：去除结尾空格 =====")
    print("结果:", repr(去除尾空("Hello   ")))

    print("\n===== 示例2：去除结尾换行符 =====")
    print("结果:", repr(去除尾空("Hello\n")))

    print("\n===== 示例3：开头空格不会被删除 =====")
    print("结果:", repr(去除尾空("   Hello   ")))

    print("\n===== 示例4：没有尾空时原样返回 =====")
    print("结果:", repr(去除尾空("Hello")))

    print("\n===== 示例5：输入不是字符串 =====")
    print("结果:", 去除尾空(123))

    print("\n===== 示例6：应用场景-清理复制来的账号尾部空白 =====")
    账号 = "user@example.com   \n"
    print("清理后:", repr(去除尾空(账号)))
