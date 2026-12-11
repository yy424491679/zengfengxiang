def 屏蔽_网页资源_字体(驱动器对象):
    """屏蔽网页中的字体资源，适用于优化加载速度、减少网页美化资源占用。

    功能说明:
        屏蔽网页中的字体资源，适用于优化加载速度、减少网页美化资源占用。

    Args:
        驱动器对象 (selenium.webdriver.remote.webdriver.WebDriver): Selenium Chrome 浏览器驱动对象（webdriver.Chrome 实例）

    Returns:
        None: CDP 命令成功执行后立即生效于当前页面加载行为。

    Notes:
        本函数通过 Chrome DevTools 协议（CDP）屏蔽网页中使用的外部字体资源，
        通常用于在自动化环境中避免字体下载所带来的延迟，尤其在表单填报、爬取数据等纯文本任务中效果显著。

        屏蔽的字体资源类型包括：
            - *.woff：Web Open Font Format
            - *.woff2：压缩版的 WOFF
            - *.ttf：TrueType 字体
            - *.otf：OpenType 字体


        1. 需使用 Chrome 浏览器并通过 Selenium 启动。
        2. 每次调用将替换当前屏蔽列表，如需组合多个资源请合并后传入或使用组合函数。
        3. 屏蔽字体资源不会影响页面文本内容，但会导致使用默认字体渲染。

    Examples:
        from zfx.谷歌填表 import 屏蔽_网页资源_字体

        驱动器对象 = 初始化_普通模式(浏览器路径, 驱动器路径)
        屏蔽_网页资源_字体(驱动器对象)
    """
    try:
        驱动器对象.execute_cdp_cmd("Network.enable", {})
        驱动器对象.execute_cdp_cmd("Network.setBlockedURLs", {
            "urls": ["*.woff", "*.woff2", "*.ttf", "*.otf"]
        })
    except Exception:
        pass


if __name__ == "__main__":
    from unittest.mock import Mock

    # 驱动和元素都是模拟对象，不会打开浏览器。
    驱动 = Mock()
    元素 = Mock()

    # 示例1：查看下发给浏览器的资源规则
    屏蔽_网页资源_字体(驱动)
    print(驱动.execute_cdp_cmd.call_args)

    # 示例2：在独立会话应用规则
    第二页 = Mock()
    屏蔽_网页资源_字体(第二页)
    print(第二页.execute_cdp_cmd.call_count)

    # 示例3：观察此接口的返回值
    print(屏蔽_网页资源_字体(驱动))

    # 示例4：浏览器不可用
    print(屏蔽_网页资源_字体(None))

    # 示例5：驱动不支持网络控制命令
    驱动.execute_cdp_cmd.side_effect = RuntimeError("模拟旧驱动")
    print(屏蔽_网页资源_字体(驱动))

    # 示例6：核对测试资源是否会被规则匹配
    from fnmatch import fnmatch
    驱动.execute_cdp_cmd.side_effect = None
    屏蔽_网页资源_字体(驱动)
    规则 = 驱动.execute_cdp_cmd.call_args.args[1]["urls"]
    for 文件 in ["cover.png", "intro.mp4", "icon.svg", "font.woff", "index.html"]:
        print(文件, "匹配规则" if any(fnmatch(文件, 项) for 项 in 规则) else "放行")
