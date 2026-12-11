import html


def HTML解码(字符串):
    """还原网页文字中的 HTML 字符引用，例如 &amp; 变为与号。

    功能说明:
        还原网页文字中的 HTML 字符引用，例如 &amp; 变为与号。

    Args:
        字符串 (str): 要进行解码的 HTML 字符串。

    Returns:
        str | None: 解码后的字符串 (str)。失败则返回 None
    """
    try:
        解码后的字符串 = html.unescape(字符串)
        return 解码后的字符串
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 还原标签符号")
    print(HTML解码("&lt;b&gt;"))

    print("示例2 · 还原与号")
    print(HTML解码("A&amp;B"))

    print("示例3 · 空文本")
    print(HTML解码(""))

    print("示例4 · 数字字符引用")
    print(HTML解码("&#20013;"))

    print("示例5 · 缺失输入")
    print(HTML解码(None))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = ["A&amp;B", "温度&lt;30℃"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = HTML解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
