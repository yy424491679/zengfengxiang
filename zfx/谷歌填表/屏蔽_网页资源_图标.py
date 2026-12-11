def 屏蔽_网页资源_图标(驱动器对象):
    """屏蔽网页中的 SVG 矢量图标资源，适用于精简页面视觉加载内容。

    功能说明:
        屏蔽网页中的 SVG 矢量图标资源，适用于精简页面视觉加载内容。

    Args:
        驱动器对象 (selenium.webdriver.remote.webdriver.WebDriver): Selenium Chrome 浏览器驱动对象（webdriver.Chrome 实例）

    Returns:
        None: CDP 命令成功执行后立即生效于当前页面加载行为。

    Notes:
        本函数通过 Chrome DevTools 协议（CDP）屏蔽网页中常见的图标格式，尤其是 SVG 矢量图，
        用于减少页面视觉元素占用资源，适合执行自动化任务时简化界面渲染，提升执行效率。

        屏蔽的图标资源类型包括：
            - *.svg：常见图标、按钮、LOGO 使用的矢量格式


        1. 本功能需配合 Chrome 浏览器和 Selenium 驱动器使用。
        2. 每次调用会替换原有的屏蔽列表，如需联合屏蔽多个类型，请使用组合函数或手动合并屏蔽项。
        3. 屏蔽图标不会影响功能性，仅影响图像展示，页面可能出现图标占位。

    Examples:
        from zfx.谷歌填表 import 屏蔽_网页资源_图标

        驱动器对象 = 初始化_普通模式(浏览器路径, 驱动器路径)
        屏蔽_网页资源_图标(驱动器对象)
    """
    try:
        驱动器对象.execute_cdp_cmd("Network.enable", {})
        驱动器对象.execute_cdp_cmd("Network.setBlockedURLs", {
            "urls": ["*.svg"]
        })
    except Exception:
        pass


if __name__ == "__main__":
    from unittest.mock import Mock

    # 驱动和元素都是模拟对象，不会打开浏览器。
    驱动 = Mock()
    元素 = Mock()

    # 示例1：查看下发给浏览器的资源规则
    屏蔽_网页资源_图标(驱动)
    print(驱动.execute_cdp_cmd.call_args)

    # 示例2：在独立会话应用规则
    第二页 = Mock()
    屏蔽_网页资源_图标(第二页)
    print(第二页.execute_cdp_cmd.call_count)

    # 示例3：观察此接口的返回值
    print(屏蔽_网页资源_图标(驱动))

    # 示例4：浏览器不可用
    print(屏蔽_网页资源_图标(None))

    # 示例5：驱动不支持网络控制命令
    驱动.execute_cdp_cmd.side_effect = RuntimeError("模拟旧驱动")
    print(屏蔽_网页资源_图标(驱动))

    # 示例6：核对测试资源是否会被规则匹配
    from fnmatch import fnmatch
    驱动.execute_cdp_cmd.side_effect = None
    屏蔽_网页资源_图标(驱动)
    规则 = 驱动.execute_cdp_cmd.call_args.args[1]["urls"]
    for 文件 in ["cover.png", "intro.mp4", "icon.svg", "font.woff", "index.html"]:
        print(文件, "匹配规则" if any(fnmatch(文件, 项) for 项 in 规则) else "放行")
