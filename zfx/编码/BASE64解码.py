import base64


def BASE64解码(编码数据):
    """把 Base64 文本还原成 UTF-8 字符串。

    功能说明:
        把 Base64 文本还原成 UTF-8 字符串。填充不完整或结果无法按 UTF-8 解码时返回 False。

    Args:
        编码数据 (str): 待解码的 BASE64 编码数据。

    Returns:
        str | Literal[False]: 成功时返回 UTF-8 文本；无法解码时返回 False。
    """
    try:
        # 将 BASE64 编码数据转换为字节串
        编码的字节串 = 编码数据.encode('utf-8')

        # 进行 BASE64 解码
        解码的字节串 = base64.b64decode(编码的字节串)

        # 将字节串解码为字符串并返回
        return 解码的字节串.decode('utf-8')
    except Exception:
        return False


if __name__ == "__main__":
    print("示例1 · 英文数据")
    print(BASE64解码("SGk="))

    print("示例2 · 中文数据")
    print(BASE64解码("5Lit5paH"))

    print("示例3 · 空文本")
    print(BASE64解码(""))

    print("示例4 · 表情数据")
    print(BASE64解码("8J+Zgg=="))

    print("示例5 · 不完整的填充")
    print(BASE64解码("abc"))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = ["5Lit5paH", "SGk=", "abc"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = BASE64解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
