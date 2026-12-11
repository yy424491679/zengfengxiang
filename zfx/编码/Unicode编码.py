def Unicode编码(字符串):
    """按字符顺序生成 Unicode 码位列表，例如一个汉字对应一个整数。

    功能说明:
        按字符顺序生成 Unicode 码位列表，例如一个汉字对应一个整数。

    Args:
        字符串 (str): 要进行编码的字符串。

    Returns:
        list[int] | None: 编码后的 Unicode 码列表 (list)。失败则返回None
    """
    try:
        编码后的列表 = [ord(char) for char in 字符串]
        return 编码后的列表
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(Unicode编码("Hello"))

    print("示例2 · 中文和表情")
    print(Unicode编码("中文🙂"))

    print("示例3 · 空文本")
    print(Unicode编码(""))

    print("示例4 · 含有换行")
    print(Unicode编码("A\nB"))

    print("示例5 · 缺失输入")
    print(Unicode编码(None))

    print("示例6 · 应用场景：逐个查看通知标题的字符码位")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "码位列表", Unicode编码(原文))
