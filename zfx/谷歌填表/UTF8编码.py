def UTF8编码(字符串):
    """将给定的字符串编码为 UTF-8 字节序列。

    功能说明:
        将给定的字符串编码为 UTF-8 字节序列。

    Args:
        字符串 (str): 要编码的字符串。

    Returns:
        bytes | Literal[False]: UTF-8 编码的字节串；转换失败返回 False。

    Notes:
        - 此函数将字符串转换为 UTF-8 编码的字节序列，适用于处理需要字节序列的情况。

    Examples:
        字节序列 = zfx_utf8.UTF8编码('你好，世界')
        if 字节序列:
            print(f"UTF-8 编码结果: {字节序列}")
        else:
            print("编码失败")
    """
    try:
        # 将字符串编码为 UTF-8 字节序列
        utf8_bytes = 字符串.encode('utf-8')
        return utf8_bytes
    except Exception:
        return False  # 如果出现异常，返回 False


if __name__ == "__main__":
    # 示例1：中文转字节
    print(UTF8编码("书目"))

    # 示例2：处理英文与数字
    print(UTF8编码("page-2"))

    # 示例3：空内容
    print(UTF8编码(""))

    # 示例4：不是预期的输入类型
    print(UTF8编码(b"text"))

    # 示例5：表情符号占用多个字节
    print(UTF8编码("📚"))

    # 示例6：处理一组网页标题
    标题 = ["春日", "夏夜"]
    for 项 in 标题:
        值 = UTF8编码(项)
        print(值, len(值), "字节")
