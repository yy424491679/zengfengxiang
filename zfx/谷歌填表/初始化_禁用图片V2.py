import os

from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver


def 初始化_禁用图片V2(浏览器路径, 驱动器路径, 启动参数=None):
    """初始化 Chrome 并禁用图片加载，适合网页采集和自动化操作。

    参数
        浏览器路径: Chrome 可执行文件路径，例如
            ``C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe``。
        驱动器路径: ChromeDriver 可执行文件路径，例如
            ``C:\\chromedriver\\chromedriver.exe``。
        启动参数: 单个启动参数、字符串列表、字符串元组或 ``None``。

    常用启动参数:
        显示与窗口:
            - ``--headless=new``: 无界面运行 Chrome，适合服务器和后台任务。
            - ``--start-maximized``: 启动后最大化浏览器窗口。
            - ``--window-size=1280,900``: 设置浏览器窗口宽度和高度。
            - ``--window-position=0,0``: 设置浏览器窗口在屏幕上的起始位置。
            - ``--disable-gpu``: 禁用 GPU 加速；通常只在虚拟机或无头模式渲染异常时使用。

        隐私与浏览环境:
            - ``--incognito``: 使用无痕模式，不保留常规浏览记录和 Cookie。
            - ``--user-data-dir=D:\\ChromeData``: 指定用户数据目录，可保留登录状态和 Cookie。
            - ``--profile-directory=Default``: 选择用户数据目录中的指定配置文件。
            - ``--lang=zh-CN``: 设置浏览器界面和首选语言。
            - ``--user-agent=自定义UA``: 覆盖浏览器发送的 User-Agent。
            - ``--disable-extensions``: 禁止加载 Chrome 扩展。
            - ``--disable-notifications``: 禁止网站弹出桌面通知请求。
            - ``--mute-audio``: 静音浏览器中的音频。

        网络与调试:
            - ``--proxy-server=http://127.0.0.1:7890``: 让浏览器流量经过指定代理。
            - ``--remote-debugging-port=9222``: 开放远程调试端口，供 DevTools 等工具连接。
            - ``--ignore-certificate-errors``: 忽略 HTTPS 证书错误，仅适合受控测试环境。

        Linux 与容器兼容:
            - ``--disable-dev-shm-usage``: 避免容器共享内存不足导致 Chrome 崩溃。
            - ``--no-sandbox``: 禁用 Chrome 沙盒，仅在受限容器确实无法启动时使用，
              会降低安全性，不建议在普通电脑上使用。

    返回值
        成功时返回浏览器驱动器对象；失败时打印具体原因并返回 ``False``。

    使用说明
        - 本函数已经通过 Chrome 首选项禁用图片，无需再添加图片屏蔽参数。
        - 每个启动参数应当作为列表中的独立元素传入，不要把多个参数拼成一个字符串。
        - ``--incognito`` 与用户数据目录用途不同：前者强调临时会话，后者用于保留状态。
        - 确保 Chrome 和 ChromeDriver 版本兼容，否则浏览器可能无法启动。
    """
    try:
        if not isinstance(浏览器路径, (str, os.PathLike)):
            raise TypeError("浏览器路径必须是字符串或路径对象")
        if not isinstance(驱动器路径, (str, os.PathLike)):
            raise TypeError("驱动器路径必须是字符串或路径对象")

        浏览器路径 = os.path.abspath(os.path.expanduser(os.fspath(浏览器路径)))
        驱动器路径 = os.path.abspath(os.path.expanduser(os.fspath(驱动器路径)))

        if not os.path.isfile(浏览器路径):
            raise FileNotFoundError(f"找不到浏览器文件: {浏览器路径}")
        if not os.path.isfile(驱动器路径):
            raise FileNotFoundError(f"找不到浏览器驱动文件: {驱动器路径}")

        if 启动参数 is None:
            参数列表 = []
        elif isinstance(启动参数, str):
            参数列表 = [启动参数]
        elif isinstance(启动参数, (list, tuple)) and all(isinstance(参数, str) for 参数 in 启动参数):
            参数列表 = list(启动参数)
        else:
            raise TypeError("启动参数必须是字符串、字符串列表、字符串元组或 None")

        chrome选项 = Options()

        # 设置浏览器的可执行文件路径
        chrome选项.binary_location = 浏览器路径

        # 禁用图片加载，提升网页加载速度
        prefs = {"profile.managed_default_content_settings.images": 2}
        chrome选项.add_experimental_option("prefs", prefs)

        # 添加自定义的启动参数
        if 参数列表:
            for 参数 in 参数列表:
                chrome选项.add_argument(参数)

        # 使用Service对象来设置驱动器路径
        服务 = Service(驱动器路径)

        # 启动浏览器
        驱动器对象 = WebDriver(service=服务, options=chrome选项)

        return 驱动器对象  # 成功返回浏览器对象
    except Exception as 错误:
        print(f"浏览器初始化失败: {type(错误).__name__}: {错误}")
        return False  # 失败返回 False


if __name__ == "__main__":
    print("===== 示例1：普通启动并禁用图片 =====")
    print(
        r'''驱动器对象 = zfx.谷歌填表.初始化_禁用图片V2(
    浏览器路径=r"D:\Chrome\chrome.exe",
    驱动器路径=r"D:\ChromeDriver\chromedriver.exe",
)'''
    )

    print("\n===== 示例2：无头模式运行 =====")
    print(
        r'''驱动器对象 = zfx.谷歌填表.初始化_禁用图片V2(
    浏览器路径=r"D:\Chrome\chrome.exe",
    驱动器路径=r"D:\ChromeDriver\chromedriver.exe",
    启动参数=["--headless=new", "--window-size=1280,900"],
)'''
    )

    print("\n===== 示例3：设置窗口大小和浏览器语言 =====")
    print(
        r'''驱动器对象 = zfx.谷歌填表.初始化_禁用图片V2(
    浏览器路径=r"D:\Chrome\chrome.exe",
    驱动器路径=r"D:\ChromeDriver\chromedriver.exe",
    启动参数=["--window-size=1440,900", "--window-position=0,0", "--lang=zh-CN"],
)'''
    )

    print("\n===== 示例4：无痕、禁止通知并静音 =====")
    print(
        r'''驱动器对象 = zfx.谷歌填表.初始化_禁用图片V2(
    浏览器路径=r"D:\Chrome\chrome.exe",
    驱动器路径=r"D:\ChromeDriver\chromedriver.exe",
    启动参数=["--incognito", "--disable-notifications", "--mute-audio"],
)'''
    )

    print("\n===== 示例5：复用用户目录以保留登录状态 =====")
    print(
        r'''驱动器对象 = zfx.谷歌填表.初始化_禁用图片V2(
    浏览器路径=r"D:\Chrome\chrome.exe",
    驱动器路径=r"D:\ChromeDriver\chromedriver.exe",
    启动参数=[
        r"--user-data-dir=D:\ChromeData",
        "--profile-directory=Default",
    ],
)'''
    )

    print("\n===== 示例6：设置代理和自定义 User-Agent =====")
    print(
        r'''驱动器对象 = zfx.谷歌填表.初始化_禁用图片V2(
    浏览器路径=r"D:\Chrome\chrome.exe",
    驱动器路径=r"D:\ChromeDriver\chromedriver.exe",
    启动参数=[
        "--proxy-server=http://127.0.0.1:7890",
        "--user-agent=Mozilla/5.0 自定义UA",
    ],
)'''
    )
