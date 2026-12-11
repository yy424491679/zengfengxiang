from bs4 import BeautifulSoup


def 提取所有图像(html文本):
    """从给定的HTML文本中提取所有图像，并返回包含图像URL的列表。

    功能说明:
        从给定的HTML文本中提取所有图像，并返回包含图像URL的列表。

    Args:
        html文本 (str): HTML 文本

    Returns:
        list[str]: 所有带 src 属性的图片地址；没有匹配或解析失败时返回空列表。
    """
    try:
        soup = BeautifulSoup(html文本, 'html.parser')
        图像列表 = [img['src'] for img in soup.find_all('img', src=True)]
        return 图像列表
    except Exception:
        return []


if __name__ == "__main__":
    from urllib.parse import urljoin

    # 示例1：提取地址
    print(提取所有图像("<img src=\"/cover.png\">"))

    # 示例2：没有地址属性的标签
    print(提取所有图像("<img alt=\"资料\">"))

    # 示例3：空地址仍会保留
    print(提取所有图像("<img src=\"\">"))

    # 示例4：同一个地址出现两次
    print(提取所有图像("<img src=\"/cover.png\"><img src=\"/cover.png\">"))

    # 示例5：无效输入
    print(提取所有图像(None))

    # 示例6：把列表页中的相对地址整理为完整网址
    图片路径 = 提取所有图像("<img src=\"/cover.png\"><img src=\"../docs\">")
    地址表 = [urljoin("https://example.org/catalog/", 相对路径) for 相对路径 in 图片路径 if 相对路径]
    print(地址表)
