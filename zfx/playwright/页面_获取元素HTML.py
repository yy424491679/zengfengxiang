def 页面_获取元素HTML(页面, 选择器: str, 等待可见: bool = True, 超时毫秒: int = 30000):
    """获取指定元素的 innerHTML（元素内部的原始 HTML 字符串）。

    功能说明:
        默认先等待该元素可见，再调用 Playwright 的 page.inner_html() 获取内容。

    Args:
        页面 (playwright.sync_api.Page): Playwright 页面对象（sync）。
        选择器 (str): 字符串，CSS 选择器。例如：
            "#main"、".card .title"、"div.list > ul > li:nth-child(1)"。
        等待可见 (bool): 布尔，是否在获取前等待元素可见（state="visible"），默认 True。
        超时毫秒 (int): 整数，等待的最大时长（仅在 等待可见=True 时生效），默认 30000 毫秒。

    Returns:
        str | Literal[False]: 返回匹配元素内部的 HTML；获取失败时返回 False。

    Notes:
        1) 若选择器匹配多个元素，本函数返回“第一个匹配元素”的 innerHTML。
        2) 若页面是异步渲染，建议保持 等待可见=True（默认），更稳。
        3) 若目标元素在 iframe 或 Shadow DOM 中，需要先切换到对应上下文后再调用。
        4) 如需 outerHTML / 纯文本，可另写：
           - 页面.eval_on_selector(选择器, "el => el.outerHTML")
           - 页面.inner_text(选择器)

    Examples:
        # 访问页面
        # 结果 = 初始化_普通模式()
        # 页面 = 结果["页面"]
        # 页面_访问网页(页面, "https://www.xbox.com/en-US/games/browse")

        容器 = ".SearchProductGrid-module__container___jew-i"
        html = 页面_获取元素HTML(页面, 容器)
        if html is not False:
            print("容器 innerHTML 长度：", len(html))
        else:
            print("获取失败")
    """
    try:
        if 等待可见:
            页面.wait_for_selector(选择器, state="visible", timeout=超时毫秒)
        return 页面.inner_html(选择器)
    except Exception as e:
        print(f"获取元素HTML失败：selector={选择器}，错误：{e}")
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟已打开的页面，示例不会启动浏览器。
    页面 = Mock()
    页面.inner_html.return_value = "<b>春日</b>"

    # 示例1：读取一个模拟页面
    print(页面_获取元素HTML(页面, ".book"))

    # 示例2：更换选择器或读取选项
    print(页面_获取元素HTML(页面, "#overview", 等待可见=False))

    # 示例3：空内容或无匹配节点
    页面.inner_html.return_value = ""
    print(页面_获取元素HTML(页面, ".book", 超时毫秒=40))

    # 示例4：无页面对象
    print(页面_获取元素HTML(None, ".book"))

    # 示例5：页面关闭导致操作失败
    页面.inner_html.side_effect = RuntimeError("页面已关闭")
    print(页面_获取元素HTML(页面, ".book"))

    # 示例6：整理书目页的读取结果
    页面.inner_html.side_effect = None
    页面.inner_html.return_value = "<b>春日</b>"
    结果 = 页面_获取元素HTML(页面, ".book")
    from html.parser import HTMLParser
    解析器 = HTMLParser()
    if 结果:
        解析器.feed(结果)
        print("已读取商品说明", 结果)
