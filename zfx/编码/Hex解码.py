def Hex解码(字符串):
    """把十六进制数字还原成字节，再按 UTF-8 读成文字。

    功能说明:
        把十六进制数字还原成字节，再按 UTF-8 读成文字。无效输入返回 None。

    Args:
        字符串 (str): 要进行解码的 Hex 码字符串。

    Returns:
        str | None: 解码后的字符串 (str)。失败则返回 None
    """
    try:
        解码后的字符串 = bytes.fromhex(字符串).decode('utf-8')
        return 解码后的字符串
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(Hex解码("4869"))

    print("示例2 · 中文字节")
    print(Hex解码("e4b8ad"))

    print("示例3 · 空文本")
    print(Hex解码(""))

    print("示例4 · 空格分隔")
    print(Hex解码("48 69"))

    print("示例5 · 非法十六进制字符")
    print(Hex解码("GG"))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = ["4869", "e4b8ad", "ZZ"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = Hex解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
