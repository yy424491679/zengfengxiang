from bs4 import BeautifulSoup


def 提取所有链接(html文本):
    """从给定的HTML文本中提取所有链接，并返回包含链接URL的列表。

    功能说明:
        从给定的HTML文本中提取所有链接，并返回包含链接URL的列表。

    Args:
        html文本 (str): HTML 文本

    Returns:
        list[str]: 所有带 href 属性的链接地址；没有匹配或解析失败时返回空列表。
    """
    try:
        soup = BeautifulSoup(html文本, 'html.parser')
        链接列表 = [a['href'] for a in soup.find_all('a', href=True)]
        return 链接列表
    except Exception:
        return []


if __name__ == "__main__":
    from urllib.parse import urljoin

    # 示例1：提取地址
    print(提取所有链接("<a href=\"/news\">"))

    # 示例2：没有地址属性的标签
    print(提取所有链接("<a name=\"目录\">入口</a>"))

    # 示例3：空地址仍会保留
    print(提取所有链接("<a href=\"\">当前页</a>"))

    # 示例4：同一个地址出现两次
    print(提取所有链接("<a href=\"/news\"><a href=\"/news\">"))

    # 示例5：无效输入
    print(提取所有链接(None))

    # 示例6：把列表页中的相对地址整理为完整网址
    链接 = 提取所有链接("<a href=\"/news\"><a href=\"../docs\">")
    地址表 = [urljoin("https://example.org/catalog/", 相对路径) for 相对路径 in 链接 if 相对路径]
    print(地址表)
