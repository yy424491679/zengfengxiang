def 页面_等待元素子项数量(页面, 容器选择器: str, 子项选择器: str, 最小数量: int,
                     超时毫秒: int = 30000, 轮询间隔秒: float = 0.2):
    """轮询检查某容器下子项元素的数量，直到达到“最小数量”或超时。

    功能说明:
        适合数据列表/瀑布流/搜索结果等需要“足量渲染”后再解析的场景。

    Args:
        页面 (playwright.sync_api.Page): Playwright 页面对象（sync）。
        容器选择器 (str): 字符串，父容器 CSS 选择器（例如商品网格容器）。
        子项选择器 (str): 字符串，子项 CSS 选择器（例如 "li" 或 ".card"）。
        最小数量 (int): 整数，期望的最少子项数量（达到即返回 True）。
        超时毫秒 (int): 整数，最大等待时长（默认 30000 毫秒）。
        轮询间隔秒 (float): 浮点数，每次检查之间的间隔（默认 0.2 秒）。

    Returns:
        bool: True 表示在超时时间内，子项数量达到或超过最小数量；False 表示超时未达标（会打印当前统计数量），或发生异常。

    Notes:
        1) 建议先调用“页面_等待元素渲染完毕(容器, visible)”确保容器已可见，再等待数量。
        2) 若页面按分页/滚动动态加载，需配合滚动/点击“加载更多”后再次调用本函数。
        3) 选择器会拼接为 f"{容器选择器} {子项选择器}" 进行统计，请确保层级关系正确。

    Examples:
        # 期望容器中至少出现 20 个 li
        页面_等待元素渲染完毕(页面, ".SearchProductGrid-module__container___jew-i")
        页面_等待元素子项数量(页面,
                        容器选择器=".SearchProductGrid-module__container___jew-i",
                        子项选择器="li",
                        最小数量=20,
                        超时毫秒=15000)
    """
    import time
    deadline = time.time() + 超时毫秒 / 1000.0
    当前数量 = 0
    选择器 = f"{容器选择器} {子项选择器}".strip()
    try:
        while time.time() < deadline:
            try:
                当前数量 = len(页面.query_selector_all(选择器))
                if 当前数量 >= 最小数量:
                    return True
            except Exception:
                # 忽略本次轮询异常，继续重试
                pass
            time.sleep(轮询间隔秒)
        print(f"等待子项数量超时：容器={容器选择器}，子项={子项选择器}，期望≥{最小数量}，实际={当前数量}")
        return False
    except Exception as e:
        print(f"等待子项数量失败：容器={容器选择器}，子项={子项选择器}，错误：{e}")
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟已打开的页面，示例不会启动浏览器。
    页面 = Mock()

    # 示例1：列表一次出现两行
    页面.query_selector_all.return_value = [Mock(), Mock()]
    print(页面_等待元素子项数量(页面, "#books", "li", 2))

    # 示例2：数量为零也满足零下限
    页面.query_selector_all.return_value = []
    print(页面_等待元素子项数量(页面, "#books", "li", 0))

    # 示例3：超时时间为零
    print(页面_等待元素子项数量(页面, "#books", "li", 1, 超时毫秒=0))

    # 示例4：逐次渲染
    页面.query_selector_all.side_effect = [[], [Mock()]]
    print(页面_等待元素子项数量(页面, "#books", "li", 1, 轮询间隔秒=0))

    # 示例5：查询持续报错直至超时
    页面.query_selector_all.side_effect = RuntimeError("模拟页面关闭")
    print(页面_等待元素子项数量(页面, "#books", "li", 1, 超时毫秒=5, 轮询间隔秒=0.001))

    # 示例6：等书目加载完毕再读取标题
    节点 = Mock()
    节点.inner_text.return_value = "秋日手册"
    页面.query_selector_all.side_effect = None
    页面.query_selector_all.return_value = [节点]
    if 页面_等待元素子项数量(页面, "#books", "li", 1):
        print([项.inner_text() for 项 in 页面.query_selector_all("#books li")])
