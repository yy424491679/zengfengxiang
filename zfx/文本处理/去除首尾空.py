def 去除首尾空(文本):
    """去除文本开头和结尾的空白字符。

    功能说明:
        - 这个函数用于同时去掉文本首尾两边的空格、制表符、换行符等空白字符。
        - 不会删除文本中间的空格。
        - 常用于清理输入框内容、账号字段、配置字段。
        - 发生异常时返回 False。

    Args:
        文本 (str): 要处理的文本。

    Returns:
        str | Literal[False]: 成功时返回去除首尾空白后的文本；失败时返回 False。
    """
    try:
        去除首尾空文本 = 文本.strip()
        return 去除首尾空文本
    except Exception:  # 捕获所有异常
        return False


if __name__ == "__main__":
    print("===== 示例1：去除首尾空格 =====")
    print("结果:", repr(去除首尾空("   Hello   ")))

    print("\n===== 示例2：去除首尾换行 =====")
    print("结果:", repr(去除首尾空("\nHello\n")))

    print("\n===== 示例3：中间空格保留 =====")
    print("结果:", repr(去除首尾空("  Hello World  ")))

    print("\n===== 示例4：空字符串 =====")
    print("结果:", repr(去除首尾空("")))

    print("\n===== 示例5：输入不是可 strip 的对象 =====")
    print("结果:", 去除首尾空(123))

    print("\n===== 示例6：应用场景-清理用户输入账号 =====")
    账号 = "  user@example.com  "
    print("清理后:", 去除首尾空(账号))
