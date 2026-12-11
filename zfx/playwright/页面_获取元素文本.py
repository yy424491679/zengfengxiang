def 页面_获取元素文本(页面, 选择器: str, 等待可见: bool = True, 超时毫秒: int = 30000,
               去除首尾空白: bool = True, 折叠空白: bool = True):
    """获取指定元素的可见文本（Playwright 的 page.inner_text()）。

    功能说明:
        默认在获取前等待元素“可见”，并对文本做基础清洗（去首尾空白、折叠连续空白）。

    Args:
        页面 (playwright.sync_api.Page): Playwright 页面对象（sync）。
        选择器 (str): 字符串，CSS 选择器。如 "#main"、".card .title"、"ul > li:nth-child(1)"。
        等待可见 (bool): 布尔，在获取前是否等待元素可见（state="visible"），默认 True。
        超时毫秒 (int): 整数，等待最大时长（仅在 等待可见=True 时生效），默认 30000 毫秒。
        去除首尾空白 (bool): 布尔，是否对结果执行 str.strip()，默认 True。
        折叠空白 (bool): 布尔，是否把连续空白压缩成单个空格（含换行/制表），默认 True。

    Returns:
        str | Literal[False]: 返回处理后的元素文本；读取失败时返回 False。

    Notes:
        1) 若选择器匹配多个元素，本函数返回“第一个匹配元素”的文本。
        2) inner_text() 只返回“可见文本”，隐藏元素内容不会被包含；
           若需拿到 textContent，可使用：
             页面.eval_on_selector(选择器, "el => el.textContent")
        3) 若元素在 iframe/Shadow DOM 内，请先切换到对应上下文。

    Examples:
        # 获取容器标题文本
        文本 = 页面_获取元素文本(页面, ".SearchProductGrid-module__container___jew-i .ProductCard-module__title___nHGIp")
        if 文本 is not False:
            print("标题：", 文本)

        # 仅出现即可（不要求可见），就把 等待可见=False
        文本2 = 页面_获取元素文本(页面, "#hidden-info", 等待可见=False)
    """
    import re
    try:
        if 等待可见:
            页面.wait_for_selector(选择器, state="visible", timeout=超时毫秒)
        文本 = 页面.inner_text(选择器)
        if 去除首尾空白 and isinstance(文本, str):
            文本 = 文本.strip()
        if 折叠空白 and isinstance(文本, str):
            文本 = re.sub(r"\s+", " ", 文本)
        return 文本
    except Exception as e:
        print(f"获取元素文本失败：selector={选择器}，错误：{e}")
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟已打开的页面，示例不会启动浏览器。
    页面 = Mock()
    页面.inner_text.return_value = "  春日\n  新品  "

    # 示例1：读取一个模拟页面
    print(页面_获取元素文本(页面, ".title"))

    # 示例2：更换选择器或读取选项
    print(页面_获取元素文本(页面, ".title", 去除首尾空白=False, 折叠空白=False))

    # 示例3：空内容或无匹配节点
    页面.inner_text.return_value = ""
    print(页面_获取元素文本(页面, ".title", 等待可见=False))

    # 示例4：无页面对象
    print(页面_获取元素文本(None, ".title"))

    # 示例5：页面关闭导致操作失败
    页面.inner_text.side_effect = RuntimeError("页面已关闭")
    print(页面_获取元素文本(页面, ".title"))

    # 示例6：整理书目页的读取结果
    页面.inner_text.side_effect = None
    页面.inner_text.return_value = "  春日\n  新品  "
    结果 = 页面_获取元素文本(页面, ".title")
    print({"标题": 结果} if 结果 else "待补标题")
