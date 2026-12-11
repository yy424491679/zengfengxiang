def 屏蔽_网页资源_视频(驱动器对象):
    """屏蔽网页中的视频与音频资源，适用于自动化脚本中减少媒体加载、提升加载效率。

    功能说明:
        屏蔽网页中的视频与音频资源，适用于自动化脚本中减少媒体加载、提升加载效率。

    Args:
        驱动器对象 (selenium.webdriver.remote.webdriver.WebDriver): Selenium Chrome 浏览器驱动对象（webdriver.Chrome 实例）

    Returns:
        None: CDP 命令成功执行后立即生效于当前页面加载行为。

    Notes:
        本函数通过 Chrome DevTools 协议（CDP）屏蔽网页中的音视频资源，
        避免页面在加载时播放视频、音频或预加载媒体文件，适合无需媒体渲染的自动化环境。

        屏蔽的媒体资源类型包括：
            - *.mp4：常见网页视频格式
            - *.webm：高效视频编码格式
            - *.mp3：网页嵌入音频格式（例如背景音乐）


        1. 本功能需在使用 Chrome 浏览器并通过 Selenium 启动时有效。
        2. 每次调用会替换前一次设置的屏蔽资源列表，如需组合屏蔽其他资源，请使用组合函数或手动合并列表。
        3. 屏蔽后网页中相关音视频播放器可能会显示加载失败、黑屏或占位图。

    Examples:
        from zfx.谷歌填表 import 屏蔽_网页资源_视频

        驱动器对象 = 初始化_普通模式(浏览器路径, 驱动器路径)
        屏蔽_网页资源_视频(驱动器对象)
    """
    try:
        驱动器对象.execute_cdp_cmd("Network.enable", {})
        驱动器对象.execute_cdp_cmd("Network.setBlockedURLs", {
            "urls": ["*.mp4", "*.webm", "*.mp3"]
        })
    except Exception:
        pass


if __name__ == "__main__":
    from unittest.mock import Mock

    # 驱动和元素都是模拟对象，不会打开浏览器。
    驱动 = Mock()
    元素 = Mock()

    # 示例1：查看下发给浏览器的资源规则
    屏蔽_网页资源_视频(驱动)
    print(驱动.execute_cdp_cmd.call_args)

    # 示例2：在独立会话应用规则
    第二页 = Mock()
    屏蔽_网页资源_视频(第二页)
    print(第二页.execute_cdp_cmd.call_count)

    # 示例3：观察此接口的返回值
    print(屏蔽_网页资源_视频(驱动))

    # 示例4：浏览器不可用
    print(屏蔽_网页资源_视频(None))

    # 示例5：驱动不支持网络控制命令
    驱动.execute_cdp_cmd.side_effect = RuntimeError("模拟旧驱动")
    print(屏蔽_网页资源_视频(驱动))

    # 示例6：核对测试资源是否会被规则匹配
    from fnmatch import fnmatch
    驱动.execute_cdp_cmd.side_effect = None
    屏蔽_网页资源_视频(驱动)
    规则 = 驱动.execute_cdp_cmd.call_args.args[1]["urls"]
    for 文件 in ["cover.png", "intro.mp4", "icon.svg", "font.woff", "index.html"]:
        print(文件, "匹配规则" if any(fnmatch(文件, 项) for 项 in 规则) else "放行")
