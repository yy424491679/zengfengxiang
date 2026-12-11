def 屏蔽_网页资源_自定义(驱动器对象, 屏蔽列表):
    """使用 Chrome DevTools 协议（CDP）屏蔽网页中指定的资源类型。

    功能说明:
        适用于自动化浏览器环境，用户可自定义需要屏蔽的资源 URL 模式，
        提高页面加载速度，节省网络资源。（建议在浏览器初始化后立即调用）

    Args:
        驱动器对象 (selenium.webdriver.remote.webdriver.WebDriver): Selenium Chrome 浏览器驱动对象（webdriver.Chrome 实例）
        屏蔽列表 (list): 包含 URL 通配符的字符串列表，表示要屏蔽的资源。例如：
            [
            "*.css",                           # 样式表文件
            "*.svg",                           # 矢量图标（LOGO、图标按钮）
            "*.png", "*.jpg", "*.jpeg", "*.gif",  # 图片资源
            "*.woff", "*.woff2", "*.ttf", "*.otf", # 字体资源
            "*.mp4", "*.mp3", "*.webm"          # 视频 / 音频资源
            ]

    Returns:
        None: 屏蔽配置将在当前页面加载流程中立即生效。

    Notes:
        1. 需使用 Chrome 浏览器，并通过 Selenium 驱动启动。
        2. 每次调用会覆盖当前的屏蔽设置，请传入完整的资源屏蔽列表。
        3. URL 模式支持通配符 *，匹配任意字符，可用于屏蔽资源路径、文件名或域名片段。
        4. CDP 屏蔽仅在当前会话生效，浏览器关闭后失效。
    """
    try:
        驱动器对象.execute_cdp_cmd("Network.enable", {})
        驱动器对象.execute_cdp_cmd("Network.setBlockedURLs", {
            "urls": 屏蔽列表
        })
    except Exception:
        pass


if __name__ == "__main__":
    from unittest.mock import Mock

    # 驱动和元素都是模拟对象，不会打开浏览器。
    驱动 = Mock()
    元素 = Mock()

    # 示例1：查看下发给浏览器的资源规则
    屏蔽_网页资源_自定义(驱动, ["*.woff", "*.png"])
    print(驱动.execute_cdp_cmd.call_args)

    # 示例2：在独立会话应用规则
    第二页 = Mock()
    屏蔽_网页资源_自定义(第二页, ["*.woff", "*.png"])
    print(第二页.execute_cdp_cmd.call_count)

    # 示例3：空列表允许加载所有资源
    print(屏蔽_网页资源_自定义(驱动, []))

    # 示例4：浏览器不可用
    print(屏蔽_网页资源_自定义(None, ["*.woff", "*.png"]))

    # 示例5：驱动不支持网络控制命令
    驱动.execute_cdp_cmd.side_effect = RuntimeError("模拟旧驱动")
    print(屏蔽_网页资源_自定义(驱动, ["*.woff", "*.png"]))

    # 示例6：核对测试资源是否会被规则匹配
    from fnmatch import fnmatch
    驱动.execute_cdp_cmd.side_effect = None
    屏蔽_网页资源_自定义(驱动, ["*.woff", "*.png"])
    规则 = 驱动.execute_cdp_cmd.call_args.args[1]["urls"]
    for 文件 in ["cover.png", "intro.mp4", "icon.svg", "font.woff", "index.html"]:
        print(文件, "匹配规则" if any(fnmatch(文件, 项) for 项 in 规则) else "放行")
