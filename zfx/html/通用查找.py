from bs4 import BeautifulSoup


def 通用查找(html文本, 标签名, 属性类型, 属性值):
    """从给定的HTML文本中，根据标签名和单个属性中包含的多个属性值查找元素，并返回包含这些元素的列表。

    功能说明:
        从给定的HTML文本中，根据标签名和单个属性中包含的多个属性值查找元素，并返回包含这些元素的列表。

    Args:
        html文本 (str): HTML 文本
        标签名 (str): 要查找的标签名（例如，a、p、div、span、img、ul、ol、li、table、tr、td、th、form、input、button、label、header、等等更多）
        属性类型 (str): 要查找的属性类型（例如，class、id、name 等）
        属性值 (str): 要查找的属性值，可以包含多个值，用空格隔开

    Returns:
        list[bs4.element.Tag]: 包含符合查询条件的标签的节点列表，可从节点读取属性和文字；没有命中或处理失败时返回空列表。

    Examples:
        查找结果 = 通用查找_单属性多值匹配(响应文本, "div", "class", "MPoNoS d3kAJw")
        print(查找结果)
    """
    try:
        soup = BeautifulSoup(html文本, 'html.parser')
        属性值列表 = 属性值.split()
        匹配元素列表 = soup.find_all(标签名)

        临时元素列表 = []
        for 元素 in 匹配元素列表:
            for 属性, 值 in 元素.attrs.items():
                if 属性 == 属性类型:
                    if isinstance(值, str):
                        值列表 = 值.split()
                        if all(item in 值列表 for item in 属性值列表):
                            临时元素列表.append(元素)
                            break
                    elif isinstance(值, list):
                        if all(item in 值 for item in 属性值列表):
                            临时元素列表.append(元素)
                            break

        return 临时元素列表
    except Exception:
        return []


if __name__ == "__main__":
    # 示例1：找到匹配项
    print(通用查找("<article class=\"entry hot\" data-kind=\"news\">通知</article>", "article", "class", "entry hot"))

    # 示例2：没有匹配的属性
    print(通用查找("<article class=\"ad\">广告</article>", "article", "class", "entry hot"))

    # 示例3：标签为空
    print(通用查找("", "article", "class", "entry hot"))

    # 示例4：包含多个候选项
    print(通用查找("<article class=\"entry hot\" data-kind=\"news\">通知</article><article class=\"entry\">完整报告标题</article>", "article", "class", "entry hot"))

    # 示例5：输入不是网页
    print(通用查找(None, "article", "class", "entry hot"))

    # 示例6：建立新闻摘要清单
    网页 = "<article class=\"entry hot\" data-kind=\"news\">通知</article><article class=\"entry hot\" data-kind=\"news\">更新</article>"
    新闻 = 通用查找(网页, "article", "class", "entry hot")
    print([项.get_text(strip=True) for 项 in 新闻])
