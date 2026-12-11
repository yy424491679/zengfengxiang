def 页面_元素是否存在(页面, 选择器: str, 等待毫秒: int = 0):
    """判断页面中是否存在指定元素。

    功能说明:
        可用于按钮、输入框、弹窗等元素是否出现的判断。

    Args:
        页面 (playwright.sync_api.Page): Playwright 页面对象（sync）。
        选择器 (str): 字符串，CSS 选择器。例如 "#login"、".btn-submit"。
        等待毫秒 (int): 整数，可选。
            - 默认 0 → 立即判断是否存在。
            - >0    → 最多等待指定毫秒，看元素是否出现。

    Returns:
        bool: True 表示元素存在；False 表示元素不存在或异常。

    Examples:
        if 页面_元素是否存在(页面, "button#login"):
            print("登录按钮存在")

        if 页面_元素是否存在(页面, ".popup-dialog", 等待毫秒=5000):
            print("5 秒内弹窗出现")
    """
    try:
        if 等待毫秒 > 0:
            页面.wait_for_selector(选择器, timeout=等待毫秒)
            return True
        else:
            return 页面.query_selector(选择器) is not None
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟已打开的页面，示例不会启动浏览器。
    页面 = Mock()
    页面.query_selector.return_value = Mock()

    # 示例1：读取一个模拟页面
    print(页面_元素是否存在(页面, "#status"))

    # 示例2：更换选择器或读取选项
    print(页面_元素是否存在(页面, "#new"))

    # 示例3：空内容或无匹配节点
    页面.query_selector.return_value = None
    print(页面_元素是否存在(页面, "#status"))

    # 示例4：无页面对象
    print(页面_元素是否存在(None, "#status"))

    # 示例5：页面关闭导致操作失败
    页面.query_selector.side_effect = RuntimeError("页面已关闭")
    print(页面_元素是否存在(页面, "#status"))

    # 示例6：整理书目页的读取结果
    页面.query_selector.side_effect = None
    页面.query_selector.return_value = Mock()
    结果 = 页面_元素是否存在(页面, "#status")
    print("检查通过" if 结果 else "结果尚未出现")
