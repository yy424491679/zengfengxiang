import os

from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver


def 初始化_普通模式V2(浏览器路径, 驱动器路径, 启动参数=None):
    """初始化 Chrome 浏览器并返回浏览器驱动对象。

    参数
        浏览器路径: Chrome 可执行文件路径。
        驱动器路径: ChromeDriver 可执行文件路径。
        启动参数: 单个启动参数、字符串列表、字符串元组或 ``None``。

    返回值
        初始化成功时返回浏览器驱动对象，失败时打印原因并返回 ``False``。

    示例
        驱动器对象 = zfx.谷歌填表.初始化_普通模式V2(
            浏览器路径,
            驱动器路径,
            ["--headless", "--disable-gpu"],
        )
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
        chrome选项.binary_location = 浏览器路径

        for 参数 in 参数列表:
            chrome选项.add_argument(参数)

        服务 = Service(驱动器路径)
        return WebDriver(service=服务, options=chrome选项)
    except Exception as 错误:
        print(f"普通模式初始化失败: {type(错误).__name__}: {错误}")
        return False
