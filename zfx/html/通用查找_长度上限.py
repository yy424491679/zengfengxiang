from bs4 import BeautifulSoup


def 通用查找_长度上限(html文本, 标签名, 属性类型, 属性值, 长度上限=None):
    """从给定的HTML文本中，根据标签名和属性类型及属性值查找元素，并返回符合长度上限的元素列表。

    功能说明:
        从给定的HTML文本中，根据标签名和属性类型及属性值查找元素，并返回符合长度上限的元素列表。

    Args:
        html文本 (str): HTML 文本
        标签名 (str): 要查找的标签名
        属性类型 (str): 要查找的属性类型（例如，class、id、src、href、alt、title、name、type 和 placeholder）
        属性值 (str): 要查找的属性值
        长度上限 (int，可选): 文本长度的上限（长度高于多少的不要），默认为 None 表示不限制长度

    Returns:
        list[bs4.element.Tag]: 包含符合查询条件的标签的节点列表，可从节点读取属性和文字；没有命中或处理失败时返回空列表。

    Examples:
        查找结果 = 通用查找_长度上限(响应文本, "div", "class", "ZPGj85", 1000)
        print(查找结果)
    """
    try:
        soup = BeautifulSoup(html文本, 'html.parser')
        属性 = {属性类型: 属性值}
        元素列表 = soup.find_all(标签名, 属性)

        # 如果提供了长度上限，进一步筛选元素列表
        if 长度上限 is not None:
            元素列表 = [元素 for 元素 in 元素列表 if len(元素.get_text()) <= 长度上限]

        return 元素列表
    except Exception:
        return []


if __name__ == "__main__":
    # 示例1：找到匹配项
    print(通用查找_长度上限("<article class=\"entry hot\" data-kind=\"news\">通知</article>", "article", "class", "entry", 长度上限=3))

    # 示例2：没有匹配的属性
    print(通用查找_长度上限("<article class=\"ad\">广告</article>", "article", "class", "entry", 长度上限=3))

    # 示例3：标签为空
    print(通用查找_长度上限("", "article", "class", "entry", 长度上限=3))

    # 示例4：包含多个候选项
    print(通用查找_长度上限("<article class=\"entry hot\" data-kind=\"news\">通知</article><article class=\"entry\">完整报告标题</article>", "article", "class", "entry", 长度上限=3))

    # 示例5：输入不是网页
    print(通用查找_长度上限(None, "article", "class", "entry", 长度上限=3))

    # 示例6：建立新闻摘要清单
    网页 = "<article class=\"entry hot\" data-kind=\"news\">通知</article><article class=\"entry hot\" data-kind=\"news\">更新</article>"
    新闻 = 通用查找_长度上限(网页, "article", "class", "entry", 长度上限=3)
    print([项.get_text(strip=True) for 项 in 新闻])
