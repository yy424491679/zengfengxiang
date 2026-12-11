def 字符串到十六进制文本(text):
    """把原文的 UTF-8 字节显示为两位十六进制数字，各字节用空格隔开。

    功能说明:
        把原文的 UTF-8 字节显示为两位十六进制数字，各字节用空格隔开。

    Args:
        text (str): 要转换的字符串。

    Returns:
        str | None: 转换后的16进制文本，每个字节用两个字符表示，中间用空格分隔。如果输入无效或出现异常，返回 None。

    Examples:
        text = "Hello, World!"
        hex_text = 字符串到十六进制文本(text)
        print("字符串转换为16进制文本:", hex_text)  # 输出: 48 65 6c 6c 6f 2c 20 57 6f 72 6c 64 21
    """
    try:
        byte_text = text.encode()
        hex_text = ' '.join([hex(byte)[2:].zfill(2) for byte in byte_text])
        return hex_text
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(字符串到十六进制文本("Hello"))

    print("示例2 · 中文和表情")
    print(字符串到十六进制文本("中文🙂"))

    print("示例3 · 空文本")
    print(字符串到十六进制文本(""))

    print("示例4 · 含有换行")
    print(字符串到十六进制文本("A\nB"))

    print("示例5 · 缺失输入")
    print(字符串到十六进制文本(None))

    print("示例6 · 应用场景：查看标签文本实际占用的字节")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "十六进制字节", 字符串到十六进制文本(原文))
