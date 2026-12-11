import base64


def BASE64编码(数据):
    """把文本或字节串转换成可复制的 Base64 文本。

    功能说明:
        把文本或字节串转换成可复制的 Base64 文本。字符串会先按 UTF-8 编码。

    Args:
        数据 (str | bytes): 待编码的数据，可以是字符串或字节串。

    Returns:
        str | Literal[False]: 编码后的 BASE64 字符串，如果编码失败或者出现异常则返回False。
    """
    try:
        # 如果输入的是字符串，将其转换为字节串
        if isinstance(数据, str):
            数据 = 数据.encode('utf-8')

        # 进行 BASE64 编码
        编码后的数据 = base64.b64encode(数据)

        # 将字节串解码为字符串并返回
        return 编码后的数据.decode('utf-8')
    except Exception:
        return False


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(BASE64编码("Hello"))

    print("示例2 · 中文和表情")
    print(BASE64编码("中文🙂"))

    print("示例3 · 空文本")
    print(BASE64编码(""))

    print("示例4 · 含有换行")
    print(BASE64编码("A\nB"))

    print("示例5 · 缺失输入")
    print(BASE64编码(None))

    print("示例6 · 应用场景：把多语言备注转换为 Base64 文本")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "Base64 文本", BASE64编码(原文))
