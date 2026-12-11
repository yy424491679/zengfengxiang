from bs4 import BeautifulSoup


def 通用查找_多个属性(html文本, 标签名, 属性字典):
    """从给定的HTML文本中，根据标签名和多个属性查找元素，并返回包含这些元素的列表。

    功能说明:
        从给定的HTML文本中，根据标签名和多个属性查找元素，并返回包含这些元素的列表。

    Args:
        html文本 (str): HTML 文本
        标签名 (str): 要查找的标签名
        属性字典 (dict): 要查找的属性字典，键为属性类型，值为属性值

    Returns:
        list[bs4.element.Tag]: 包含符合查询条件的标签的节点列表，可从节点读取属性和文字；没有命中或处理失败时返回空列表。

    Examples:
        查找结果 = 通用查找_多个属性(html文本, "div", {"class": "item", "id": "123"})
        print(查找结果)
    """
    try:
        soup = BeautifulSoup(html文本, 'html.parser')
        元素列表 = soup.find_all(标签名, 属性字典)
        return 元素列表
    except Exception:
        return []


if __name__ == "__main__":
    # 示例1：找到匹配项
    print(通用查找_多个属性("<article class=\"entry hot\" data-kind=\"news\">通知</article>", "article", {"class": "entry", "data-kind": "news"}))

    # 示例2：没有匹配的属性
    print(通用查找_多个属性("<article class=\"ad\">广告</article>", "article", {"class": "entry", "data-kind": "news"}))

    # 示例3：标签为空
    print(通用查找_多个属性("", "article", {"class": "entry", "data-kind": "news"}))

    # 示例4：包含多个候选项
    print(通用查找_多个属性("<article class=\"entry hot\" data-kind=\"news\">通知</article><article class=\"entry\">完整报告标题</article>", "article", {"class": "entry", "data-kind": "news"}))

    # 示例5：输入不是网页
    print(通用查找_多个属性(None, "article", {"class": "entry", "data-kind": "news"}))

    # 示例6：建立新闻摘要清单
    网页 = "<article class=\"entry hot\" data-kind=\"news\">通知</article><article class=\"entry hot\" data-kind=\"news\">更新</article>"
    新闻 = 通用查找_多个属性(网页, "article", {"class": "entry", "data-kind": "news"})
    print([项.get_text(strip=True) for 项 in 新闻])
