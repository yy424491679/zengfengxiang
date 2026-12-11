def ZFX编码(字符串):
    """将文字的 UTF-32 字节按每个字符一组写成十六进制文本，各组之间用空格分开。

    功能说明:
        将文字的 UTF-32 字节按每个字符一组写成十六进制文本，各组之间用空格分开。

    Args:
        字符串 (str): 要编码的 Unicode 字符串。

    Returns:
        str | None: ZFX编码的字符串 (str)。失败则返回 None
    """
    try:
        # 将字符串编码为 UTF-32 字节序列
        utf32_bytes = 字符串.encode('utf-32')

        # 转换为易读的十六进制表示
        自定义编码字符串 = ''.join(f'{utf32_bytes[i]:02X}{utf32_bytes[i + 1]:02X}{utf32_bytes[i + 2]:02X}{utf32_bytes[i + 3]:02X} ' for i in range(4, len(utf32_bytes), 4))  # 跳过 BOM

        return 自定义编码字符串.strip()  # 移除末尾的空格
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(ZFX编码("Hello"))

    print("示例2 · 中文和表情")
    print(ZFX编码("中文🙂"))

    print("示例3 · 空文本")
    print(ZFX编码(""))

    print("示例4 · 含有换行")
    print(ZFX编码("A\nB"))

    print("示例5 · 缺失输入")
    print(ZFX编码(None))

    print("示例6 · 应用场景：为多语言备注生成 ZFX 文本")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "ZFX 文本", ZFX编码(原文))
