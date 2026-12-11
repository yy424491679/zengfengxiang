from bs4 import BeautifulSoup


def 提取所有指定标签(html文本, 标签名):
    """从给定的HTML文本中提取所有指定的标签，并返回包含这些标签的列表。

    功能说明:
        从给定的HTML文本中提取所有指定的标签，并返回包含这些标签的列表。

    Args:
        html文本 (str): HTML 文本
        标签名 (str): 要提取的标签名

    Returns:
        list[bs4.element.Tag]: 包含符合查询条件的标签的节点列表，可从节点读取属性和文字；没有命中或处理失败时返回空列表。

    Notes:
        常用标签名示例:
            - 'a': 超链接
            - 'p': 段落
            - 'div': 区块
            - 'span': 行内区块
            - 'img': 图像
            - 'ul': 无序列表
            - 'ol': 有序列表
            - 'li': 列表项
            - 'table': 表格
            - 'tr': 表格行
            - 'td': 表格单元格
            - 'th': 表格表头
            - 'form': 表单
            - 'input': 输入框
            - 'button': 按钮
            - 'label': 标签
            - 'header': 页头
            - 'footer': 页脚
            - 'nav': 导航
            - 'section': 章节
            - 'article': 文章
            - 'aside': 旁注内容
            - 'iframe': 内联框架
            - 'h1', 'h2', 'h3', 'h4', 'h5', 'h6': 标题
            - 'meta': 元数据
            - 'link': 链接到外部资源
            - 'script': 脚本
    """
    try:
        soup = BeautifulSoup(html文本, 'html.parser')
        标签列表 = soup.find_all(标签名)
        return 标签列表
    except Exception:
        return []


if __name__ == "__main__":
    # 示例1：提取一段标签
    print(提取所有指定标签("<article>公告</article>", "article"))

    # 示例2：按出现顺序读取文本
    print([项.get_text() for 项 in 提取所有指定标签("<article>通知</article><article>活动</article>", "article")])

    # 示例3：只有其他标签时返回空列表
    print(提取所有指定标签("<footer>版权信息</footer>", "article"))

    # 示例4：空文档
    print(提取所有指定标签("", "article"))

    # 示例5：无法解析的输入
    print(提取所有指定标签(None, "article"))

    # 示例6：从列表页整理带编号的条目
    网页 = '<article data-id="17">春季课程</article><article data-id="29">秋季课程</article>'
    条目 = 提取所有指定标签(网页, "article")
    目录 = {项["data-id"]: 项.get_text(strip=True) for 项 in 条目 if 项.has_attr("data-id")}
    print(目录)
