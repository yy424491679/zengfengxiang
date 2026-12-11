import html


def HTML编码(字符串):
    """将网页文本中的与号、尖括号和引号换成 HTML 字符引用，例如 < 变为 &lt;。

    功能说明:
        将网页文本中的与号、尖括号和引号换成 HTML 字符引用，例如 < 变为 &lt;。

    Args:
        字符串 (str): 要进行编码的字符串。

    Returns:
        str | None: 编码后的 HTML 字符串 (str)。失败则返回 None
    """
    try:
        编码后的字符串 = html.escape(字符串)
        return 编码后的字符串
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 转换与号")
    print(HTML编码("A&B"))

    print("示例2 · 含有标签的文本")
    print(HTML编码("<p>中文</p>"))

    print("示例3 · 空文本")
    print(HTML编码(""))

    print("示例4 · 属性引号")
    print(HTML编码('"带引号"'))

    print("示例5 · 缺失输入")
    print(HTML编码(None))

    print("示例6 · 应用场景：把用户输入转换为可放入网页的文本")
    评论列表 = ["今天 < 30℃", "A & B"]
    for 评论 in 评论列表:
        print("<p>" + HTML编码(评论) + "</p>")
