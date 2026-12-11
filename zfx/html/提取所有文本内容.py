from bs4 import BeautifulSoup


def 提取所有文本内容(html文本):
    """从给定的HTML文本中提取所有文本内容，并返回一个包含所有文本内容的字符串。

    功能说明:
        从给定的HTML文本中提取所有文本内容，并返回一个包含所有文本内容的字符串。

    Args:
        html文本 (str): HTML 文本

    Returns:
        str: 按函数规则拼接并去除两端空白的全文；失败时返回空字符串。
    """
    try:
        soup = BeautifulSoup(html文本, 'html.parser')
        文本内容 = soup.get_text()
        return 文本内容.strip()
    except Exception:
        return ""


if __name__ == "__main__":
    # 示例1：取得正文
    print(提取所有文本内容("<p>欢迎</p>"))

    # 示例2：多个相邻标签
    print(提取所有文本内容("<b>甲</b><i>乙</i>"))

    # 示例3：首尾空白
    print(提取所有文本内容("  <p> 商品 </p>  "))

    # 示例4：没有正文
    print(提取所有文本内容("<img src=\"cover.png\">"))

    # 示例5：无效输入
    print(提取所有文本内容(None))

    # 示例6：整理内容清单
    片段 = ["<p>一楼</p>", "<p></p>", "<p>三楼</p>"]
    楼层 = [提取所有文本内容(项) for 项 in 片段]
    print(" / ".join(文本 for 文本 in 楼层 if 文本))
