from bs4 import BeautifulSoup


def 提取所有标题(html文本):
    """从给定的HTML文本中提取所有标题标签，并返回包含标题文本的列表。

    功能说明:
        从给定的HTML文本中提取所有标题标签，并返回包含标题文本的列表。

    Args:
        html文本 (str): HTML 文本

    Returns:
        list[str]: 从 h1 到 h6 依次收集的标题文本；没有匹配或解析失败时返回空列表。
    """
    try:
        soup = BeautifulSoup(html文本, 'html.parser')
        标题列表 = []
        for i in range(1, 7):
            标签名 = f'h{i}'
            标题列表.extend([标题.get_text() for 标题 in soup.find_all(标签名)])
        return 标题列表
    except Exception:
        return []


if __name__ == "__main__":
    # 示例1：一级标题
    print(提取所有标题("<h1>目录</h1>"))

    # 示例2：按标题等级汇总
    print(提取所有标题("<h3>细节</h3><h1>概览</h1>"))

    # 示例3：空标题也占一项
    print(提取所有标题("<h2></h2>"))

    # 示例4：正文不是标题
    print(提取所有标题("<p>正文</p>"))

    # 示例5：无效输入
    print(提取所有标题(None))

    # 示例6：整理内容清单
    标题 = 提取所有标题("<h1>手册</h1><h2>安装</h2><h2>使用</h2>")
    for 序号, 文本 in enumerate(标题, 1):
        print(序号, 文本)
