def 屏蔽_网页资源_图片(驱动器对象):
    """屏蔽网页中的图片资源，适用于自动化脚本中提升加载速度、减少资源占用。

    功能说明:
        屏蔽网页中的图片资源，适用于自动化脚本中提升加载速度、减少资源占用。

    Args:
        驱动器对象 (selenium.webdriver.remote.webdriver.WebDriver): Selenium Chrome 浏览器驱动对象（webdriver.Chrome 实例）

    Returns:
        None: CDP 命令成功执行后立即生效于当前页面加载行为。

    Notes:
        本函数通过 Chrome DevTools 协议（CDP）屏蔽网页中的图片资源，
        避免加载图片造成页面延迟或带宽占用。适合用于表单填报、数据提取等对图像无关的场景。

        屏蔽的图片资源类型包括：
            - *.jpg：常见网页图片格式
            - *.jpeg：JPG 的另一种扩展格式
            - *.png：透明图、界面图常用格式
            - *.gif：动图格式


        1. 该功能依赖于 Chrome 浏览器的 DevTools 协议（CDP），仅适用于通过 Selenium 启动的 Chrome。
        2. 每次调用会替换之前的屏蔽规则，若需要组合屏蔽，请使用 zfx 中的其他组合函数或手动传参。
        3. 本函数不影响页面结构，仅影响资源下载，屏蔽后页面上可能出现图片加载失败的图标或占位。

    Examples:
        from zfx.谷歌填表 import 屏蔽_网页资源_图片

        驱动器对象 = 初始化_普通模式(浏览器路径, 驱动器路径)
        屏蔽_网页资源_图片(驱动器对象)
    """
    try:
        驱动器对象.execute_cdp_cmd("Network.enable", {})
        驱动器对象.execute_cdp_cmd("Network.setBlockedURLs", {
            "urls": ["*.jpg", "*.jpeg", "*.png", "*.gif"]
        })
    except Exception:
        pass


if __name__ == "__main__":
    from unittest.mock import Mock

    # 驱动和元素都是模拟对象，不会打开浏览器。
    驱动 = Mock()
    元素 = Mock()

    # 示例1：查看下发给浏览器的资源规则
    屏蔽_网页资源_图片(驱动)
    print(驱动.execute_cdp_cmd.call_args)

    # 示例2：在独立会话应用规则
    第二页 = Mock()
    屏蔽_网页资源_图片(第二页)
    print(第二页.execute_cdp_cmd.call_count)

    # 示例3：观察此接口的返回值
    print(屏蔽_网页资源_图片(驱动))

    # 示例4：浏览器不可用
    print(屏蔽_网页资源_图片(None))

    # 示例5：驱动不支持网络控制命令
    驱动.execute_cdp_cmd.side_effect = RuntimeError("模拟旧驱动")
    print(屏蔽_网页资源_图片(驱动))

    # 示例6：核对测试资源是否会被规则匹配
    from fnmatch import fnmatch
    驱动.execute_cdp_cmd.side_effect = None
    屏蔽_网页资源_图片(驱动)
    规则 = 驱动.execute_cdp_cmd.call_args.args[1]["urls"]
    for 文件 in ["cover.png", "intro.mp4", "icon.svg", "font.woff", "index.html"]:
        print(文件, "匹配规则" if any(fnmatch(文件, 项) for 项 in 规则) else "放行")
