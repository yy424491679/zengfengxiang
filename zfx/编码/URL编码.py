import urllib.parse


def URL编码(字符串):
    """将中文、空格等转换成 URL 百分号编码，斜杠会保留。

    功能说明:
        将中文、空格等转换成 URL 百分号编码，斜杠会保留。

    Args:
        字符串 (str): 要进行编码的字符串。

    Returns:
        str | None: 编码后的字符串 (str)。发生异常则返回None
    """
    try:
        编码后的字符串 = urllib.parse.quote(字符串)
        return 编码后的字符串
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 中文和空格")
    print(URL编码("上海 天气"))

    print("示例2 · 斜杠分隔的路径")
    print(URL编码("a/b"))

    print("示例3 · 空文本")
    print(URL编码(""))

    print("示例4 · 查询分隔符")
    print(URL编码("a&b=1"))

    print("示例5 · 缺失输入")
    print(URL编码(None))

    print("示例6 · 应用场景：编码搜索框中的中文关键词")
    查询词 = ["上海 天气", "茶 & 咖啡"]
    for 关键词 in 查询词:
        print("搜索路径", "/search?q=" + URL编码(关键词))
