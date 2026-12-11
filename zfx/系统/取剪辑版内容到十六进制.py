import pyperclip


def 取剪辑版内容到十六进制():
    """读取当前剪贴板内容，并转成十六进制文本。

    功能说明:
        - 这个函数用于把剪贴板里的文本按字节转成十六进制字符串。
        - 它适合查看文本编码、检查隐藏字符、分析接口签名原文这类场景。
        - 如果剪贴板为空，会返回空字符串；如果读取失败，则返回 ``None``。

    返回值
        成功时返回十六进制字符串；剪贴板为空时返回 ``""``；失败时返回 ``None``。
    """
    try:
        内容 = pyperclip.paste()
        if 内容 == "":
            return ""
        if 内容:
            字节内容 = 内容.encode("utf-8")
            return " ".join(hex(字节)[2:].zfill(2) for 字节 in 字节内容)
        return ""
    except Exception:
        return None


if __name__ == "__main__":
    print("===== 示例1：基础用法-普通文本转十六进制 =====")
    pyperclip.copy("ABC")
    print("结果:", 取剪辑版内容到十六进制())

    print("\n===== 示例2：基础用法-中文文本转十六进制 =====")
    pyperclip.copy("你好")
    print("结果:", 取剪辑版内容到十六进制())

    print("\n===== 示例3：边界情况-空字符串转十六进制 =====")
    pyperclip.copy("")
    print("结果:", 取剪辑版内容到十六进制())

    print("\n===== 示例4：边界情况-带空格文本也能转换 =====")
    pyperclip.copy("A B")
    print("结果:", 取剪辑版内容到十六进制())

    print("\n===== 示例5：异常情况-函数内部失败时返回None =====")
    print("结果:", 取剪辑版内容到十六进制())
