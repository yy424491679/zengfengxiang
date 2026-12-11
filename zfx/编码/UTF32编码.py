def UTF32编码(字符串):
    """将文字转换为带字节序标记的 UTF-32 字节串。

    功能说明:
        将文字转换为带字节序标记的 UTF-32 字节串。

    Args:
        字符串 (str): 要编码的 Unicode 字符串。

    Returns:
        bytes | None: UTF-32 编码的字节序列 (bytes)。失败则返回 None
    """
    try:
        # 将字符串编码为 UTF-32 字节序列
        utf32_bytes = 字符串.encode('utf-32')
        return utf32_bytes
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(UTF32编码("Hello"))

    print("示例2 · 中文和表情")
    print(UTF32编码("中文🙂"))

    print("示例3 · 空文本")
    print(UTF32编码(""))

    print("示例4 · 含有换行")
    print(UTF32编码("A\nB"))

    print("示例5 · 缺失输入")
    print(UTF32编码(None))

    print("示例6 · 应用场景：查看不同字符的 UTF-32 数据")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "UTF-32 字节串", UTF32编码(原文))
