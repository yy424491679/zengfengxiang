def 关闭浏览器(驱动器对象):
    """关闭并退出已启动的浏览器，释放相关资源。

    功能说明:
        关闭并退出已启动的浏览器，释放相关资源。

    Args:
        驱动器对象 (selenium.webdriver.remote.webdriver.WebDriver): 通过 Selenium 启动的浏览器驱动对象，例如通过 谷歌填表.初始化_普通模式 或 谷歌填表.初始化_禁用图片 函数获取的对象。

    Returns:
        bool: 成功关闭时返回 True。驱动的退出命令抛出异常时返回 False。

    Examples:
        from zfx import 谷歌填表
        驱动器对象 = 谷歌填表.初始化_普通模式(浏览器路径, 驱动器路径, 启动参数)

        # 浏览器操作

        关闭结果 = 谷歌填表.关闭浏览器(驱动器对象)

        if 关闭结果:
            print("浏览器已成功关闭")
        else:
            print("浏览器关闭失败")
    """
    try:
        # 尝试关闭浏览器
        驱动器对象.quit()  # 关闭所有关联的窗口并释放所有资源
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 使用模拟驱动，不会打开浏览器。
    驱动 = Mock()

    # 示例1：操作模拟页面或元素
    print(关闭浏览器(驱动))

    # 示例2：在另一个模拟会话使用
    另一个 = Mock()
    print(关闭浏览器(另一个), 另一个.quit.called)

    # 示例3：查看驱动收到的命令
    驱动.quit.reset_mock()
    关闭浏览器(驱动)
    print(驱动.quit.call_args)

    # 示例4：缺少页面或元素
    print(关闭浏览器(None))

    # 示例5：模拟驱动已断开
    驱动.quit.side_effect = RuntimeError("模拟驱动断开")
    print(关闭浏览器(驱动))

    # 示例6：逐页读取书单，页面加载中断也要释放浏览器
    驱动.quit.side_effect = None
    驱动.get.side_effect = [None, TimeoutError("第二页超时")]
    驱动.title = "春季书单"
    已读取 = []
    try:
        for 路径 in ["books/1", "books/2"]:
            驱动.get("https://example.org/" + 路径)
            已读取.append(驱动.title)
    except TimeoutError as 错误:
        print("未读完全部书单", 错误)
    finally:
        print("已退出浏览器", 关闭浏览器(驱动))
    print("已读取", 已读取)
