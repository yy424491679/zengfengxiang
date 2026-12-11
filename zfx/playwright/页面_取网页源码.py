def 页面_取网页源码(页面, 保存到文件: str = None):
    """获取当前页面的完整 HTML 源码。

    功能说明:
        获取当前页面的完整 HTML 源码。

    Args:
        页面 (playwright.sync_api.Page): Playwright 的页面对象（由 初始化_普通模式 返回的字典中 "页面" 字段）。
        保存到文件 (str): 可选。传入路径时会把源码写入到该文件（UTF-8 编码）。

    Returns:
        str | Literal[False]: 返回页面当前的 HTML 源码；获取失败时返回 False。

    Examples:
        结果 = 初始化_普通模式()
        if 结果:
            页面 = 结果["页面"]
            页面_访问网页(页面, "https://example.com", 等待秒数=2)

            html = 页面_取网页源码(页面, 保存到文件="example.html")
            print("源码长度：", len(html))

            # 关闭
            结果["上下文"].close()
            结果["浏览器"].close()
            结果["引擎"].stop()
    """
    try:
        html = 页面.content()
        if 保存到文件:
            with open(保存到文件, "w", encoding="utf-8") as f:
                f.write(html)
        return html
    except Exception as e:
        print("获取网页源码失败：", e)
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟已打开的页面，示例不会启动浏览器。
    页面 = Mock()
    from pathlib import Path
    from tempfile import TemporaryDirectory

    页面.content.return_value = "<title>书目</title>"

    # 示例1：只读取字符串
    print(页面_取网页源码(页面))

    # 示例2：另存为 UTF-8 文件
    with TemporaryDirectory() as 目录:
        路径 = Path(目录) / "书目.html"
        页面_取网页源码(页面, str(路径))
        print(路径.read_text("utf-8"))

    # 示例3：空文档
    页面.content.return_value = ""
    print(repr(页面_取网页源码(页面)))

    # 示例4：无效的保存位置
    with TemporaryDirectory() as 目录:
        print(页面_取网页源码(页面, 目录))

    # 示例5：页面已关闭
    页面.content.side_effect = RuntimeError("页面已关闭")
    print(页面_取网页源码(页面))

    # 示例6：抓取两份离线快照对比标题
    页面.content.side_effect = ["<title>春</title>", "<title>夏</title>"]
    第一版 = 页面_取网页源码(页面)
    第二版 = 页面_取网页源码(页面)
    print("标题页面已变化", 第一版 != 第二版)
