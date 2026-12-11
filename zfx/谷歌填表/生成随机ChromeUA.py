import random


def 生成随机ChromeUA():
    """动态生成一个随机的 Windows 10 或 Windows 11 的 Chrome 浏览器 User-Agent。

    功能说明:
        动态生成一个随机的 Windows 10 或 Windows 11 的 Chrome 浏览器 User-Agent。

    Returns:
        str: 返回一个随机生成的 Windows 10 或 Windows 11 的 Chrome 浏览器 User-Agent。如果生成过程中出现错误，返回一个默认的 User-Agent。

    Examples:
        ua = 生成随机ChromeUA()
        print(ua)

        # 在需要传递 User-Agent 作为参数时，例如在 Selenium 中
        options.add_argument(f"--user-agent={ua}")
    """
    try:
        # Windows 版本列表，只包含 Windows 10 和 Windows 11
        windows_versions = ["Windows NT 10.0", "Windows NT 11.0"]

        # 常见的 Chrome 浏览器版本
        chrome_versions = [
            "114.0.5735", "113.0.5672", "112.0.5615", "111.0.5563",
            "110.0.5481", "109.0.5414", "108.0.5359", "107.0.5304",
            "106.0.5249", "105.0.5195", "104.0.5112", "103.0.5060"
        ]

        # 随机生成构建号的范围
        build_numbers = range(50, 150)  # 随机生成如 114.0.5735.**110** 的数字

        # 随机选择 Windows 版本、Chrome 版本和构建号
        windows_version = random.choice(windows_versions)
        chrome_version = random.choice(chrome_versions)
        build_number = random.choice(build_numbers)

        # 生成并返回 User-Agent 字符串
        ua = f"Mozilla/5.0 ({windows_version}; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{chrome_version}.{build_number} Safari/537.36"
        return ua

    except Exception:
        return "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"


if __name__ == "__main__":
    from unittest.mock import patch

    # 示例1：查看一个浏览器标识
    print(生成随机ChromeUA())

    # 示例2：提取浏览器版本
    print(生成随机ChromeUA().split("Chrome/")[1].split()[0])

    # 示例3：确认标识中带有系统字段
    print("Windows NT" in 生成随机ChromeUA())

    # 示例4：随机选择失败时使用内置默认值
    with patch("random.choice", side_effect=RuntimeError()):
        print(生成随机ChromeUA())

    # 示例5：用固定随机选择复现兼容性问题
    with patch("random.choice", side_effect=lambda 候选: 候选[0]):
        print(生成随机ChromeUA())

    # 示例6：制作两份用于页面兼容测试的请求头
    for 编号 in (1, 2):
        请求头 = {"User-Agent": 生成随机ChromeUA(), "Accept-Language": "zh-CN"}
        print(编号, 请求头)
