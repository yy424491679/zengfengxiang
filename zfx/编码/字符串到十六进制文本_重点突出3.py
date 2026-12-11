def 字符串到十六进制文本_重点突出3(完整字符串, 重点字符串1, 重点字符串2, 重点字符串3):
    """将原文转为 UTF-8 十六进制字节，用终端颜色标出匹配的重点词。

    功能说明:
        将原文转为 UTF-8 十六进制字节，用终端颜色标出匹配的重点词。空重点词会被跳过。

    Args:
        完整字符串 (str): 要转换的字符串。
        重点字符串1 (str): 需要重点突出的第一个字符串。
        重点字符串2 (str): 需要重点突出的第二个字符串。
        重点字符串3 (str): 需要重点突出的第三个字符串。

    Returns:
        str | None: 转换后的16进制文本，每个字节用两个字符表示，中间用空格分隔。空重点词会被忽略，其他重点词按参数顺序优先匹配。输入无效时返回 None。

    Examples:
        完整字符串 = "Hello, World!"
        重点字符串1 = "Hello"
        重点字符串2 = "World"
        重点字符串3 = "o"
        字符串到十六进制文本_重点突出3(完整字符串, 重点字符串1, 重点字符串2, 重点字符串3)
        # 输出: 48 65 6c 6c 6f 2c 20 57 6f 72 6c 64 21
        # 并且 "Hello" 的十六进制文本以红色输出，"World" 的十六进制文本以绿色输出，"o" 的十六进制文本以黄色输出
    """
    try:
        byte_text = 完整字符串.encode()
        highlight_bytes1 = 重点字符串1.encode()
        highlight_bytes2 = 重点字符串2.encode()
        highlight_bytes3 = 重点字符串3.encode()
        hex_text_list = []
        i = 0

        while i < len(byte_text):
            if highlight_bytes1 and byte_text.startswith(highlight_bytes1, i):
                # 如果匹配到重点字符串1
                hex_str = ' '.join(f"{b:02x}" for b in byte_text[i:i+len(highlight_bytes1)])
                hex_text_list.append(f"\033[91m{hex_str}\033[0m")
                i += len(highlight_bytes1)
            elif highlight_bytes2 and byte_text.startswith(highlight_bytes2, i):
                # 如果匹配到重点字符串2
                hex_str = ' '.join(f"{b:02x}" for b in byte_text[i:i+len(highlight_bytes2)])
                hex_text_list.append(f"\033[92m{hex_str}\033[0m")
                i += len(highlight_bytes2)
            elif highlight_bytes3 and byte_text.startswith(highlight_bytes3, i):
                # 如果匹配到重点字符串3
                hex_str = ' '.join(f"{b:02x}" for b in byte_text[i:i+len(highlight_bytes3)])
                hex_text_list.append(f"\033[93m{hex_str}\033[0m")
                i += len(highlight_bytes3)
            else:
                # 处理单字节和多字节字符
                if byte_text[i] < 128:
                    # 单字节字符
                    char_bytes = [byte_text[i]]
                    i += 1
                else:
                    # 多字节字符，根据UTF-8编码进行处理
                    if byte_text[i] & 0b11110000 == 0b11110000:
                        # 4字节字符
                        char_bytes = byte_text[i:i + 4]
                        i += 4
                    elif byte_text[i] & 0b11100000 == 0b11100000:
                        # 3字节字符
                        char_bytes = byte_text[i:i + 3]
                        i += 3
                    elif byte_text[i] & 0b11000000 == 0b11000000:
                        # 2字节字符
                        char_bytes = byte_text[i:i + 2]
                        i += 2

                hex_str = ' '.join(f"{b:02x}" for b in char_bytes)
                hex_text_list.append(hex_str)

        hex_text = ' '.join(hex_text_list)
        return hex_text
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 标记英文字节")
    print(字符串到十六进制文本_重点突出3("ABC", "A", "B", "C"))

    print("示例2 · 标记中文字节")
    print(字符串到十六进制文本_重点突出3("中文", "中", "文", "字"))

    print("示例3 · 空原文")
    print(字符串到十六进制文本_重点突出3("", "A", "B", "C"))

    print("示例4 · 第一个重点词为空")
    print(字符串到十六进制文本_重点突出3("ABC", "", "B", "C"))

    print("示例5 · 无效原文")
    print(字符串到十六进制文本_重点突出3(None, "A", "B", "C"))

    print("示例6 · 应用场景：查看日志中的状态词字节")
    日志行 = ["OK 完成", "ERR 无法读取", "WAIT 排队"]
    for 原文 in 日志行:
        print(原文, 字符串到十六进制文本_重点突出3(原文, "ERR", "WAIT", "OK"))
