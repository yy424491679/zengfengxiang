def UTF8解码(字节串):
    """把 UTF-8 字节串还原成文本。

    功能说明:
        把 UTF-8 字节串还原成文本。遇到无效字节时返回 False。

    Args:
        字节串 (bytes): 要解码的 UTF-8 编码的字节序列。

    Returns:
        str | Literal[False]: 如果成功解码，则返回表示解码后的 Unicode 字符串，否则返回 False。

    Examples:
        字节串 = b'\\xe7\\xac\\x91\\xe7\\xac\\x91'
        print(编码_UTF8解码(字节串))
    """
    try:
        解码后字符串 = 字节串.decode('utf-8')
        return 解码后字符串
    except Exception:
        return False


if __name__ == "__main__":
    print("示例1 · 英文数据")
    print(UTF8解码(b"Hi"))

    print("示例2 · 中文数据")
    print(UTF8解码("中文".encode("utf-8")))

    print("示例3 · 空字节串")
    print(UTF8解码(b""))

    print("示例4 · 换行符")
    print(UTF8解码(b"A\nB"))

    print("示例5 · 损坏的字节")
    print(UTF8解码(b"\xff"))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = [b"OK", "已完成".encode("utf-8"), b"\xff"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = UTF8解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
