import urllib.parse


def URL解码(字符串):
    """还原 URL 中的百分号编码，字面加号保持原样。

    功能说明:
        还原 URL 中的百分号编码，字面加号保持原样。

    Args:
        字符串 (str): 要进行解码的字符串。

    Returns:
        str | None: 解码后的字符串 (str)。发生异常则返回None
    """
    try:
        解码后的字符串 = urllib.parse.unquote(字符串)
        return 解码后的字符串
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 中文编码")
    print(URL解码("%E4%B8%AD"))

    print("示例2 · 编码后的空格")
    print(URL解码("A%20B"))

    print("示例3 · 空文本")
    print(URL解码(""))

    print("示例4 · 加号字符")
    print(URL解码("A+B"))

    print("示例5 · 缺失输入")
    print(URL解码(None))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = ["%E8%8C%B6", "A%20B"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = URL解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
