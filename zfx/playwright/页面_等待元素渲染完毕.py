def 页面_等待元素渲染完毕(页面, 选择器: str, 状态: str = "visible", 超时毫秒: int = 30000):
    """等待指定元素达到目标状态（默认：可见），用于解决页面尚未渲染完成就取元素导致的异常。

    功能说明:
        常用于：首次加载列表容器、弹层出现/消失、加载指示器的显示/隐藏等。

    Args:
        页面 (playwright.sync_api.Page): Playwright 页面对象（sync）。
        选择器 (str): 字符串，CSS 选择器。如 ".SearchProductGrid-module__container___jew-i"、"#login"、"div.card > a"。
        状态 (str): 字符串，等待的目标状态。
            可选：
            "attached" → 元素出现在 DOM（不要求可见）
            "visible"  → 元素出现在 DOM 且可见（默认）
            "hidden"   → 元素在 DOM 中但不可见，或不存在
            "detached" → 元素从 DOM 移除
        超时毫秒 (int): 整数，最大等待时间（默认 30000 毫秒 = 30s）。

    Returns:
        bool: True 表示等待成功（元素已达到目标状态）；False 表示等待失败（超时或异常），并打印错误信息。

    Notes:
        1) 若页面为异步渲染，建议先等待容器 "visible"，再做后续查询。
        2) 等待元素消失可用 state="hidden" 或 "detached"（根据你的语义选择）。
        3) 若你的目标元素属于 iframe/Shadow DOM，需要先切到对应上下文再等待。

    Examples:
        # 等待商品容器渲染完成（可见）
        页面_等待元素渲染完毕(页面, ".SearchProductGrid-module__container___jew-i", 状态="visible", 超时毫秒=20000)

        # 等待加载动画消失
        页面_等待元素渲染完毕(页面, ".loading-spinner", 状态="hidden")

        # 等待弹窗从 DOM 移除
        页面_等待元素渲染完毕(页面, "#dialog-root", 状态="detached")
    """
    try:
        页面.wait_for_selector(选择器, state=状态, timeout=超时毫秒)
        return True
    except Exception as e:
        print(f"等待元素渲染失败：selector={选择器}, state={状态}, timeout={超时毫秒}，错误：{e}")
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟已打开的页面，示例不会启动浏览器。
    页面 = Mock()

    # 示例1：完成一次页面操作
    print(页面_等待元素渲染完毕(页面, "#results"))

    # 示例2：换一个目标或使用另一种选项
    print(页面_等待元素渲染完毕(页面, ".spinner", 状态="hidden"))

    # 示例3：指定范围、等待时间或边界输入
    print(页面_等待元素渲染完毕(页面, "#results", 超时毫秒=100))

    # 示例4：页面对象不可用
    print(页面_等待元素渲染完毕(None, "#results"))

    # 示例5：浏览器执行时报告错误
    页面.wait_for_selector.side_effect = RuntimeError("模拟页面失效")
    print(页面_等待元素渲染完毕(页面, "#results"))

    # 示例6：从页面操作结果决定下一步
    页面.wait_for_selector.side_effect = None
    页面.inner_text.return_value = "2 条搜索结果"
    if 页面_等待元素渲染完毕(页面, "#results"):
        print("到达预期状态后读取内容", 页面.inner_text("#results"))
