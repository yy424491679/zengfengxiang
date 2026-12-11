def 页面_获取元素列表(页面, 容器选择器: str, 标签: str = None):
    """获取指定容器下的多个元素对象，并以列表形式返回。

    功能说明:
        可用于批量处理，如遍历商品卡片、列表项等。

    Args:
        页面 (playwright.sync_api.Page): Playwright 页面对象（sync）。
        容器选择器 (str): 字符串，CSS 选择器，用于定位父容器。
            例如 ".list-container"、"#main"。
        标签 (str): 字符串，可选。若传入则查找容器下的指定标签，
            常见示例：
            "li"    → 列表项
            "div"   → 普通块级元素
            "span"  → 行内容器（常用于文字片段）
            "a"     → 超链接
            "img"   → 图片
            "input" → 输入框
            "button"→ 按钮
            "p"     → 段落
            "h1"~"h6" → 标题标签
            若不传，仅返回容器自身。

    Returns:
        list[ElementHandle] | Literal[False]: 按页面查询顺序返回元素句柄，未匹配到时返回空列表；查询失败时返回 False。

    Notes:
        1) 若需获取元素文本内容，可配合 页面_获取元素文本()。
        2) 返回的为元素对象列表，可继续 query_selector / inner_text 等操作。
        3) 若目标元素在 iframe/Shadow DOM 内，请先切换上下文。

    Examples:
        # 获取容器下的所有 li 项
        列表 = 页面_获取元素列表(页面, ".SearchProductGrid-module__container___jew-i", "li")
        print("找到数量：", len(列表))

        # 获取容器下的所有 a 链接
        链接们 = 页面_获取元素列表(页面, ".nav-bar", "a")
        for 链接 in 链接们:
            print("链接文本：", 链接.inner_text())

        # 获取容器自身
        容器 = 页面_获取元素列表(页面, ".SearchProductGrid-module__container___jew-i")
        print("容器数量：", len(容器))
    """
    try:
        if 标签:
            选择器 = f"{容器选择器} {标签}"
        else:
            选择器 = 容器选择器
        元素列表 = 页面.query_selector_all(选择器)
        return 元素列表 if 元素列表 else []
    except Exception as e:
        print(f"获取元素列表失败：容器={容器选择器}, 标签={标签}, 错误：{e}")
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟已打开的页面，示例不会启动浏览器。
    页面 = Mock()
    页面.query_selector_all.return_value = [Mock(), Mock()]

    # 示例1：读取一个模拟页面
    print(页面_获取元素列表(页面, "#items", "li"))

    # 示例2：更换选择器或读取选项
    print(页面_获取元素列表(页面, ".card"))

    # 示例3：空内容或无匹配节点
    页面.query_selector_all.return_value = []
    print(页面_获取元素列表(页面, "#empty", "li"))

    # 示例4：无页面对象
    print(页面_获取元素列表(None, "#items", "li"))

    # 示例5：页面关闭导致操作失败
    页面.query_selector_all.side_effect = RuntimeError("页面已关闭")
    print(页面_获取元素列表(页面, "#items", "li"))

    # 示例6：整理书目页的读取结果
    页面.query_selector_all.side_effect = None
    页面.query_selector_all.return_value = [Mock(), Mock()]
    for 节点, 书名 in zip(页面.query_selector_all.return_value, ["春日", "夏夜"]):
        节点.inner_text.return_value = 书名
    结果 = 页面_获取元素列表(页面, "#items", "li")
    for 编号, 节点 in enumerate(结果 or [], 1):
        print("书目", 编号, 节点.inner_text())
