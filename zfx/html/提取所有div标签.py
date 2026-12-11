from bs4 import BeautifulSoup


def 提取所有div标签(html文本):
    """从给定的HTML文本中提取所有的<div>标签，并返回包含这些标签的列表。

    功能说明:
        从给定的HTML文本中提取所有的<div>标签，并返回包含这些标签的列表。

    Args:
        html文本 (str): HTML 文本

    Returns:
        list[bs4.element.Tag]: 包含div 标签的节点列表，可从节点读取属性和文字；没有命中或处理失败时返回空列表。
    """
    try:
        soup = BeautifulSoup(html文本, 'html.parser')
        div_tags = soup.find_all('div')
        return div_tags
    except Exception:
        return []


if __name__ == "__main__":
    # 示例1：提取一段标签
    print(提取所有div标签("<div>公告</div>"))

    # 示例2：按出现顺序读取文本
    print([项.get_text() for 项 in 提取所有div标签("<div>通知</div><div>活动</div>")])

    # 示例3：只有其他标签时返回空列表
    print(提取所有div标签("<footer>版权信息</footer>"))

    # 示例4：空文档
    print(提取所有div标签(""))

    # 示例5：无法解析的输入
    print(提取所有div标签(None))

    # 示例6：从列表页整理带编号的条目
    网页 = '<div data-id="17">春季课程</div><div data-id="29">秋季课程</div>'
    条目 = 提取所有div标签(网页)
    目录 = {项["data-id"]: 项.get_text(strip=True) for 项 in 条目 if 项.has_attr("data-id")}
    print(目录)
