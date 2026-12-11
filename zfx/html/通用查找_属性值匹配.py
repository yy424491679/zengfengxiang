from bs4 import BeautifulSoup


def 通用查找_属性值匹配(html文本, 属性值):
    """从给定的HTML文本中查找所有属性值匹配的元素（匹配所有标签和所有属性类型），并返回包含这些元素的列表。

    功能说明:
        从给定的HTML文本中查找所有属性值匹配的元素（匹配所有标签和所有属性类型），并返回包含这些元素的列表。

    Args:
        html文本 (str): HTML 文本
        属性值 (str): 要查找的属性值，可以包含多个值，用空格隔开

    Returns:
        list[bs4.element.Tag]: 包含符合查询条件的标签的节点列表，可从节点读取属性和文字；没有命中或处理失败时返回空列表。

    Examples:
        查找结果 = 通用查找_属性值匹配(响应文本, "ZPGj85")
        print(查找结果)
    """
    try:
        soup = BeautifulSoup(html文本, 'html.parser')
        属性值列表 = 属性值.split()
        元素列表 = []

        # 遍历所有元素
        for 元素 in soup.find_all(True):
            # 遍历元素的所有属性，检查是否有属性值匹配
            for 属性, 值 in 元素.attrs.items():
                if isinstance(值, list):
                    if all(属性值 in 值 for 属性值 in 属性值列表):
                        元素列表.append(元素)
                        break
                elif isinstance(值, str):
                    值列表 = 值.split()
                    if all(属性值 in 值列表 for 属性值 in 属性值列表):
                        元素列表.append(元素)
                        break

        return 元素列表
    except Exception:
        return []


if __name__ == "__main__":
    # 示例1：找到匹配项
    print(通用查找_属性值匹配("<article class=\"entry hot\" data-kind=\"news\">通知</article>", "entry hot"))

    # 示例2：没有匹配的属性
    print(通用查找_属性值匹配("<article class=\"ad\">广告</article>", "entry hot"))

    # 示例3：标签为空
    print(通用查找_属性值匹配("", "entry hot"))

    # 示例4：包含多个候选项
    print(通用查找_属性值匹配("<article class=\"entry hot\" data-kind=\"news\">通知</article><article class=\"entry\">完整报告标题</article>", "entry hot"))

    # 示例5：输入不是网页
    print(通用查找_属性值匹配(None, "entry hot"))

    # 示例6：建立新闻摘要清单
    网页 = "<article class=\"entry hot\" data-kind=\"news\">通知</article><article class=\"entry hot\" data-kind=\"news\">更新</article>"
    新闻 = 通用查找_属性值匹配(网页, "entry hot")
    print([项.get_text(strip=True) for 项 in 新闻])
