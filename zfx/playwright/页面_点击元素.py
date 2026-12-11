def 页面_点击元素(页面, 选择器: str, 等待可见: bool = True, 超时毫秒: int = 30000):
    """点击指定选择器对应的元素。

    功能说明:
        用于 class、id、属性选择器等方式定位按钮/链接/任意可点击元素。

    Args:
        页面 (playwright.sync_api.Page): Playwright 页面对象（sync）。
        选择器 (str): 字符串，CSS 选择器。例如：
            "#submit"、".btn-login"、"button[type='submit']"
        等待可见 (bool): 布尔，是否在点击前等待元素可见，默认 True。
        超时毫秒 (int): 整数，等待的最大时长（仅在 等待可见=True 时生效），默认 30000 毫秒。

    Returns:
        bool: True 表示点击成功；False 表示失败，并打印异常信息。

    Examples:
        # 点击 id="submit" 的按钮
        页面_点击元素(页面, "#submit")

        # 点击 class="btn-login" 的按钮
        页面_点击元素(页面, ".btn-login")

        # 点击带有自定义属性的按钮
        页面_点击元素(页面, "button[data-testid='login']")
    """
    try:
        if 等待可见:
            页面.wait_for_selector(选择器, state="visible", timeout=超时毫秒)
        页面.click(选择器)
        return True
    except Exception as e:
        print(f"点击元素失败：selector={选择器}, 错误：{e}")
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟已打开的页面，示例不会启动浏览器。
    页面 = Mock()

    # 示例1：完成一次页面操作
    print(页面_点击元素(页面, "#submit"))

    # 示例2：换一个目标或使用另一种选项
    print(页面_点击元素(页面, ".primary", 等待可见=False))

    # 示例3：指定范围、等待时间或边界输入
    print(页面_点击元素(页面, "#ready", 超时毫秒=50))

    # 示例4：页面对象不可用
    print(页面_点击元素(None, "#submit"))

    # 示例5：浏览器执行时报告错误
    页面.click.side_effect = RuntimeError("模拟页面失效")
    print(页面_点击元素(页面, "#submit"))

    # 示例6：从页面操作结果决定下一步
    页面.click.side_effect = None
    if 页面_点击元素(页面, "#submit"):
        print("已点击", 页面.click.call_args.args[0])
