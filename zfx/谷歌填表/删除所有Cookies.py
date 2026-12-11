def 删除所有Cookies(驱动器对象):
    """删除当前页面的所有 Cookies。

    功能说明:
        删除当前页面的所有 Cookies。

    Args:
        驱动器对象 (selenium.webdriver.remote.webdriver.WebDriver): 浏览器驱动对象。

    Returns:
        bool: 成功返回 True，失败返回 False。
    """
    try:
        驱动器对象.delete_all_cookies()
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 驱动和元素都是模拟对象，不会打开浏览器。
    驱动 = Mock()
    元素 = Mock()

    # 示例1：操作模拟页面或元素
    print(删除所有Cookies(驱动))

    # 示例2：在另一个模拟会话使用
    另一个 = Mock()
    print(删除所有Cookies(另一个), 另一个.delete_all_cookies.called)

    # 示例3：连续操作两次
    驱动.delete_all_cookies.reset_mock()
    删除所有Cookies(驱动)
    删除所有Cookies(驱动)
    print("调用次数", 驱动.delete_all_cookies.call_count)

    # 示例4：缺少页面或元素
    print(删除所有Cookies(None))

    # 示例5：模拟驱动已断开
    驱动.delete_all_cookies.side_effect = RuntimeError("模拟驱动断开")
    print(删除所有Cookies(驱动))

    # 示例6：根据操作结果更新任务记录
    驱动.delete_all_cookies.side_effect = None
    驱动.reset_mock()
    if 删除所有Cookies(驱动):
        print("下次运行将使用新会话", 驱动.delete_all_cookies.called)
