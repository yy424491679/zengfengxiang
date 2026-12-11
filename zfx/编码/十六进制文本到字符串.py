def 十六进制文本到字符串(hex_text):
    """读取两位一组的十六进制字节，按 UTF-8 还原原文；字节之间可以有空格。

    功能说明:
        读取两位一组的十六进制字节，按 UTF-8 还原原文；字节之间可以有空格。

    Args:
        hex_text (str): 要转换的16进制文本，每个字节用两个字符表示，中间用空格分隔。

    Returns:
        str | None: 转换后的字符串。如果输入无效或出现异常，返回 None。

    Examples:
        converted_text = 十六进制文本到字符串("48 65 6c 6c 6f 2c 20 57 6f 72 6c 64 21")
        print("16进制文本转换为字符串:", converted_text)  # 输出: Hello, World!
    """
    try:
        byte_text = bytes.fromhex(hex_text.replace(' ', ''))
        text = byte_text.decode()
        return text
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 空格分隔的字节")
    print(十六进制文本到字符串("48 69"))

    print("示例2 · 中文字节")
    print(十六进制文本到字符串("e4 b8 ad"))

    print("示例3 · 空文本")
    print(十六进制文本到字符串(""))

    print("示例4 · 连续十六进制数字")
    print(十六进制文本到字符串("4869"))

    print("示例5 · 非法字符")
    print(十六进制文本到字符串("GG"))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = ["48 69", "e4 b8 ad", "ZZ"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = 十六进制文本到字符串(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
