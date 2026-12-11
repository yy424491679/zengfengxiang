def ASCII编码(字符串):
    """把每个字符换成整数编号。

    功能说明:
        把每个字符换成整数编号。英语字母和中文都可以转换，如 A 的编号为 65。

    Args:
        字符串 (str): 要进行编码的字符串。

    Returns:
        list[int] | None: 每个字符对应的 Unicode 码位列表 (list)。失败则返回 None
    """
    try:
        编码后的列表 = [ord(char) for char in 字符串]
        return 编码后的列表
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(ASCII编码("Hello"))

    print("示例2 · 中文和表情")
    print(ASCII编码("中文🙂"))

    print("示例3 · 空文本")
    print(ASCII编码(""))

    print("示例4 · 含有换行")
    print(ASCII编码("A\nB"))

    print("示例5 · 缺失输入")
    print(ASCII编码(None))

    print("示例6 · 应用场景：逐个查看通知标题的字符码位")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "码位列表", ASCII编码(原文))
