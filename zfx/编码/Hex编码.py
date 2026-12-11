def Hex编码(字符串):
    """把文本先转成 UTF-8 字节，再把每个字节写成两位十六进制数字，结果连在一起。

    功能说明:
        把文本先转成 UTF-8 字节，再把每个字节写成两位十六进制数字，结果连在一起。

    Args:
        字符串 (str): 要进行编码的字符串。

    Returns:
        str | None: 编码后的 Hex 码字符串 (str)。失败则返回 None
    """
    try:
        编码后的字符串 = 字符串.encode('utf-8').hex()
        return 编码后的字符串
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(Hex编码("Hello"))

    print("示例2 · 中文和表情")
    print(Hex编码("中文🙂"))

    print("示例3 · 空文本")
    print(Hex编码(""))

    print("示例4 · 含有换行")
    print(Hex编码("A\nB"))

    print("示例5 · 缺失输入")
    print(Hex编码(None))

    print("示例6 · 应用场景：为多语言备注生成十六进制文本")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "十六进制文本", Hex编码(原文))
