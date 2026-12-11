from bs4 import BeautifulSoup


def 通用查找_标签和属性值匹配(html文本, 标签名, 属性值):
    """从给定的HTML文本中，根据标签名查找所有属性值匹配的元素（会匹配所有的属性类型），并返回包含这些元素的列表。

    功能说明:
        从给定的HTML文本中，根据标签名查找所有属性值匹配的元素（会匹配所有的属性类型），并返回包含这些元素的列表。

    Args:
        html文本 (str): HTML 文本
        标签名 (str): 要查找的标签名（例如，a、p、div、span、img、ul、ol、li、table、tr、td、th、form、input、button、label、header、等等更多）
        属性值 (str): 要查找的属性值，可以包含多个值，用空格隔开

    Returns:
        list[bs4.element.Tag]: 包含符合查询条件的标签的节点列表，可从节点读取属性和文字；没有命中或处理失败时返回空列表。

    Examples:
        # 查找结果 = 通用查找_标签和属性值匹配(响应文本, "div", "d-table-row rating individual-rating")
        查找结果 = 通用查找_标签和属性值匹配(响应文本, "div", "d-table-row")
        print(查找结果)
    """
    try:
        soup = BeautifulSoup(html文本, 'html.parser')
        属性值列表 = 属性值.split()
        匹配元素列表 = soup.find_all(标签名)

        for 属性值 in 属性值列表:
            临时元素列表 = []
            for 元素 in 匹配元素列表:
                for 属性, 值 in 元素.attrs.items():
                    if isinstance(值, list):
                        if 属性值 in 值:
                            临时元素列表.append(元素)
                            break
                    elif isinstance(值, str):
                        if 属性 == 'class':
                            if 属性值 in 值.split():
                                临时元素列表.append(元素)
                                break
                        else:
                            if 属性值 == 值:
                                临时元素列表.append(元素)
                                break
            匹配元素列表 = 临时元素列表

        return 匹配元素列表
    except Exception:
        return []


if __name__ == "__main__":
    # 示例1：找到匹配项
    print(通用查找_标签和属性值匹配("<article class=\"entry hot\" data-kind=\"news\">通知</article>", "article", "entry hot"))

    # 示例2：没有匹配的属性
    print(通用查找_标签和属性值匹配("<article class=\"ad\">广告</article>", "article", "entry hot"))

    # 示例3：标签为空
    print(通用查找_标签和属性值匹配("", "article", "entry hot"))

    # 示例4：包含多个候选项
    print(通用查找_标签和属性值匹配("<article class=\"entry hot\" data-kind=\"news\">通知</article><article class=\"entry\">完整报告标题</article>", "article", "entry hot"))

    # 示例5：输入不是网页
    print(通用查找_标签和属性值匹配(None, "article", "entry hot"))

    # 示例6：建立新闻摘要清单
    网页 = "<article class=\"entry hot\" data-kind=\"news\">通知</article><article class=\"entry hot\" data-kind=\"news\">更新</article>"
    新闻 = 通用查找_标签和属性值匹配(网页, "article", "entry hot")
    print([项.get_text(strip=True) for 项 in 新闻])
