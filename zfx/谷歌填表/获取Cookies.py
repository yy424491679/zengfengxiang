def 获取Cookies(驱动器对象):
    """获取当前页面的所有 Cookies。

    功能说明:
        获取当前页面的所有 Cookies。

    Args:
        驱动器对象 (selenium.webdriver.remote.webdriver.WebDriver): 浏览器驱动对象。

    Returns:
        list[dict[str, object]] | None: 每个字典描述一个 Cookie；没有记录时返回空列表，调用失败时返回 None。
    """
    try:
        # 获取所有 Cookies
        cookies = 驱动器对象.get_cookies()
        return cookies  # 成功返回 Cookies 列表
    except Exception:
        return None  # 发生异常时返回 None


if __name__ == "__main__":
    from unittest.mock import Mock

    # 驱动和元素都是模拟对象，不会打开浏览器。
    驱动 = Mock()
    元素 = Mock()

    # 示例1：读取一个已准备好的测试页面
    驱动.get_cookies.return_value = [{"name": "lang", "value": "zh"}]
    print(获取Cookies(驱动))

    # 示例2：读取另一个标签页
    新页 = Mock()
    新页.get_cookies.return_value = []
    print(获取Cookies(新页))

    # 示例3：空页面或没有该属性
    print(获取Cookies(object()))

    # 示例4：尚未建立连接
    print(获取Cookies(None))

    # 示例5：服务断线后无法读取
    驱动.get_cookies.side_effect = OSError()
    print(获取Cookies(驱动))

    # 示例6：为页面汇总信息
    驱动 = Mock()
    驱动.get_cookies.return_value = [{"name": "lang", "value": "zh"}]
    值 = 获取Cookies(驱动)
    print({项["name"]: 项["value"] for 项 in 值 or []})
