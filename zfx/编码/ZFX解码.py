def ZFX解码(ZFX编码字符串):
    """读取 ZFX 格式中按小端顺序写出的 UTF-32 十六进制字节，还原为原文。

    功能说明:
        读取 ZFX 格式中按小端顺序写出的 UTF-32 十六进制字节，还原为原文。

    Args:
        ZFX编码字符串 (str): ZFX编码的字符串。

    Returns:
        str | None: 解码后的原始字符串 (str)。失败则返回 None
    """
    try:
        # 将ZFX编码字符串转换为 UTF-32 字节序列
        字节序列 = bytearray()

        for hex_str in ZFX编码字符串.split():
            字节序列.extend(bytes.fromhex(hex_str))

        # 添加 UTF-32 BOM
        utf32_bytes = b'\xff\xfe\x00\x00' + bytes(字节序列)

        # 将 UTF-32 字节序列解码为原始字符串
        decoded_string = utf32_bytes.decode('utf-32')
        return decoded_string
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 英文字母")
    print(ZFX解码("41000000"))

    print("示例2 · 中文字符")
    print(ZFX解码("2D4E0000"))

    print("示例3 · 空文本")
    print(ZFX解码(""))

    print("示例4 · 多个字符")
    print(ZFX解码("41000000 42000000"))

    print("示例5 · 损坏的编码")
    print(ZFX解码("GG"))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = ["41000000 42000000", "2D4E0000", "GG"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = ZFX解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
