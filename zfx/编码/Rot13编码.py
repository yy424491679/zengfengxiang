def Rot13编码(字符串):
    """把英文大小写字母向后轮换十三位，其他字符原样保留。

    功能说明:
        把英文大小写字母向后轮换十三位，其他字符原样保留。再调用一次可以还原。

    Args:
        字符串 (str): 要进行编码的字符串。

    Returns:
        str | None: 编码后的字符串 (str)。
    """
    try:
        return 字符串.translate(str.maketrans(
            "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
            "NOPQRSTUVWXYZABCDEFGHIJKLMnopqrstuvwxyzabcdefghijklm"))
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(Rot13编码("Hello"))

    print("示例2 · 中文和表情")
    print(Rot13编码("中文🙂"))

    print("示例3 · 空文本")
    print(Rot13编码(""))

    print("示例4 · 含有换行")
    print(Rot13编码("A\nB"))

    print("示例5 · 缺失输入")
    print(Rot13编码(None))

    print("示例6 · 应用场景：还原英文谜题中的提示词")
    谜题提示 = ["urneg", "oyhr", "中 abba"]
    for 序号, 提示 in enumerate(谜题提示, start=1):
        print("线索", 序号, Rot13编码(提示))
