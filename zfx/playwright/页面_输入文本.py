def 页面_输入文本(页面, 选择器: str, 文本: str, 延迟: int = 0):
    """在指定的输入框中输入文本。

    功能说明:
        在指定的输入框中输入文本。

    Args:
        页面 (playwright.sync_api.Page): Playwright 的页面对象（由 初始化_普通模式 返回的字典中 "页面" 字段）。
        选择器 (str): 字符串，用于定位输入框的 CSS 选择器。
            常见写法示例：
            "#id值"                  → 按 id 定位
            ".class值"               → 按 class 定位
            "input[name='q']"        → 按 name 属性定位
            "form.login input[type='text']" → 组合选择器
        文本 (str): 要输入的字符串。
        延迟 (int): 可选。逐字输入时每个字符的间隔（毫秒）。
            - 默认 0 → 直接填充（推荐，快且稳定）。
            - >0    → 模拟人工逐字输入（更真实）。

    Returns:
        bool: 成功时返回 True；如果失败，返回 False，并打印异常信息。

    Examples:
        页面_输入文本(页面, "input[name='wd']", "Playwright Python")
        页面_输入文本(页面, "#username", "fengxiang", 延迟=100)
    """
    try:
        if 延迟 > 0:
            页面.type(选择器, 文本, delay=延迟)
        else:
            页面.fill(选择器, 文本)
        return True
    except Exception as e:
        print("输入文本失败：", e)
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟已打开的页面，示例不会启动浏览器。
    页面 = Mock()

    # 示例1：完成一次页面操作
    print(页面_输入文本(页面, "#search", "图书"))

    # 示例2：换一个目标或使用另一种选项
    print(页面_输入文本(页面, "#search", ""))

    # 示例3：指定范围、等待时间或边界输入
    print(页面_输入文本(页面, "#search", "手册", 延迟=5))

    # 示例4：页面对象不可用
    print(页面_输入文本(None, "#search", "图书"))

    # 示例5：浏览器执行时报告错误
    页面.fill.side_effect = RuntimeError("模拟页面失效")
    print(页面_输入文本(页面, "#search", "图书"))

    # 示例6：从页面操作结果决定下一步
    页面.fill.side_effect = None
    if 页面_输入文本(页面, "#search", "图书"):
        print("当前搜索内容", 页面.fill.call_args.args[1])
