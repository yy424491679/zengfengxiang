import os

from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver


def _整理可选路径(路径, 参数名称, 检查文件=True):
    """整理一个可选路径，并按需检查文件是否存在。"""
    if 路径 is None:
        return None
    if not isinstance(路径, (str, os.PathLike)):
        raise TypeError(f"{参数名称}必须是字符串、路径对象或 None")

    完整路径 = os.path.abspath(os.path.expanduser(os.fspath(路径)))
    if 检查文件 and not os.path.isfile(完整路径):
        raise FileNotFoundError(f"找不到{参数名称}: {完整路径}")
    return 完整路径


def _整理字符串序列(值, 参数名称):
    """把单个字符串、列表、元组或空值整理为字符串列表。"""
    if 值 is None:
        return []
    if isinstance(值, str):
        return [值]
    if isinstance(值, (list, tuple)) and all(isinstance(项目, str) for 项目 in 值):
        return list(值)
    raise TypeError(f"{参数名称}必须是字符串、字符串列表、字符串元组或 None")


def _整理扩展路径(值):
    """把单个扩展路径、路径列表、路径元组或空值整理为列表。"""
    if 值 is None:
        return []
    if isinstance(值, (str, os.PathLike)):
        return [值]
    if isinstance(值, (list, tuple)) and all(isinstance(路径, (str, os.PathLike)) for 路径 in 值):
        return list(值)
    raise TypeError("扩展路径必须是路径、路径列表、路径元组或 None")


def _检查字典(值, 参数名称):
    """检查可选字典及其键名类型。"""
    if 值 is None:
        return {}
    if not isinstance(值, dict) or not all(isinstance(键, str) for 键 in 值):
        raise TypeError(f"{参数名称}必须是键名为字符串的字典或 None")
    return dict(值)


def 初始化_专家模式V2(
    浏览器路径=None,
    驱动器路径=None,
    启动参数=None,
    实验选项=None,
    能力设置=None,
    *,
    浏览器选项=None,
    服务对象=None,
    服务设置=None,
    扩展路径=None,
    保持连接=True,
    配置选项=None,
    启动后执行=None,
    驱动器工厂=None,
    失败时抛出异常=False,
):
    """以开放底层对象和配置钩子的方式初始化 Chrome。

    前五个参数兼容基础专家模式。高级参数必须使用关键字传递。

    配置顺序:
        1. 使用传入的 ``浏览器选项``，未传时创建新的 ``Options``。
        2. 依次叠加浏览器路径、启动参数、实验选项、能力设置和扩展。
        3. 调用 ``配置选项``，允许使用者最终检查或修改 Options。
        4. 使用 ``服务对象``，或根据驱动器路径与服务设置创建 Service。
        5. 创建驱动器并调用 ``启动后执行``。

    参数
        浏览器路径: Chrome 可执行文件路径；为 ``None`` 时使用系统默认 Chrome。
        驱动器路径: ChromeDriver 路径；为 ``None`` 时允许 Selenium Manager 自动处理。
        启动参数: 单个启动参数、字符串列表、字符串元组或 ``None``。
        实验选项: 传递给 ``Options.add_experimental_option`` 的字典。
        能力设置: 传递给 ``Options.set_capability`` 的字典。
        浏览器选项: 使用者预先创建的 Chrome ``Options`` 对象。
        服务对象: 使用者预先创建的 Chrome ``Service`` 对象。
        服务设置: 创建 Service 时使用的关键字参数字典。
        扩展路径: 单个扩展路径，或扩展路径列表、元组。
        保持连接: 传递给 WebDriver 的 ``keep_alive``。
        配置选项: 创建驱动器前调用的函数，接收 Options；可以原地修改，
            也可以返回一个新的 Options 对象。
        启动后执行: 驱动器创建后调用的函数，接收驱动器对象。
        驱动器工厂: 自定义驱动器创建函数；默认使用 Chrome WebDriver。
            调用时会收到 ``service``、``options`` 和 ``keep_alive`` 三个关键字参数。
        失败时抛出异常: 为 ``True`` 时保留原始异常；否则打印原因并返回 ``False``。

    返回值
        初始化成功时返回驱动器对象，失败时根据设置抛出异常或返回 ``False``。

    示例
        def 最终配置(选项):
            选项.page_load_strategy = "eager"
            选项.enable_bidi = True
            选项.timeouts = {"pageLoad": 30000, "script": 30000}

        def 启动后配置(驱动器):
            驱动器.set_window_size(1280, 900)

        驱动器对象 = zfx.谷歌填表.初始化_专家模式V2(
            浏览器路径,
            驱动器路径,
            启动参数=["--incognito"],
            实验选项={"excludeSwitches": ["enable-automation"]},
            能力设置={"goog:loggingPrefs": {"performance": "ALL"}},
            服务设置={"log_output": "chromedriver.log"},
            扩展路径=[r"D:\插件.crx"],
            配置选项=最终配置,
            启动后执行=启动后配置,
        )
    """
    驱动器对象 = None
    try:
        if not isinstance(保持连接, bool):
            raise TypeError("保持连接必须是布尔值")
        if not isinstance(失败时抛出异常, bool):
            raise TypeError("失败时抛出异常必须是布尔值")
        if 配置选项 is not None and not callable(配置选项):
            raise TypeError("配置选项必须是可调用对象或 None")
        if 启动后执行 is not None and not callable(启动后执行):
            raise TypeError("启动后执行必须是可调用对象或 None")
        if 驱动器工厂 is not None and not callable(驱动器工厂):
            raise TypeError("驱动器工厂必须是可调用对象或 None")

        浏览器路径 = _整理可选路径(浏览器路径, "浏览器文件")
        驱动器路径 = _整理可选路径(驱动器路径, "浏览器驱动文件")
        参数列表 = _整理字符串序列(启动参数, "启动参数")
        扩展列表 = _整理扩展路径(扩展路径)
        实验选项 = _检查字典(实验选项, "实验选项")
        能力设置 = _检查字典(能力设置, "能力设置")
        服务设置 = _检查字典(服务设置, "服务设置")

        if 浏览器选项 is None:
            chrome选项 = Options()
        elif isinstance(浏览器选项, Options):
            chrome选项 = 浏览器选项
        else:
            raise TypeError("浏览器选项必须是 Chrome Options 对象或 None")

        if 浏览器路径 is not None:
            chrome选项.binary_location = 浏览器路径

        for 参数 in 参数列表:
            chrome选项.add_argument(参数)
        for 键, 值 in 实验选项.items():
            chrome选项.add_experimental_option(键, 值)
        for 键, 值 in 能力设置.items():
            chrome选项.set_capability(键, 值)
        for 路径 in 扩展列表:
            chrome选项.add_extension(_整理可选路径(路径, "扩展文件"))

        if 配置选项 is not None:
            配置结果 = 配置选项(chrome选项)
            if 配置结果 is not None:
                if not isinstance(配置结果, Options):
                    raise TypeError("配置选项的返回值必须是 Chrome Options 对象或 None")
                chrome选项 = 配置结果

        if 服务对象 is not None:
            if not isinstance(服务对象, Service):
                raise TypeError("服务对象必须是 Chrome Service 对象或 None")
            if 驱动器路径 is not None or 服务设置:
                raise ValueError("传入服务对象后，不能同时传入驱动器路径或服务设置")
            服务 = 服务对象
        else:
            if 驱动器路径 is not None:
                if "executable_path" in 服务设置:
                    raise ValueError("驱动器路径和服务设置中的 executable_path 不能同时传入")
                服务设置["executable_path"] = 驱动器路径
            服务 = Service(**服务设置)

        创建驱动器 = 驱动器工厂 or WebDriver
        驱动器对象 = 创建驱动器(
            service=服务,
            options=chrome选项,
            keep_alive=保持连接,
        )

        if 启动后执行 is not None:
            启动后执行(驱动器对象)

        return 驱动器对象
    except Exception as 错误:
        if 驱动器对象 is not None and hasattr(驱动器对象, "quit"):
            try:
                驱动器对象.quit()
            except Exception:
                pass

        if 失败时抛出异常 is True:
            raise

        print(f"专家模式初始化失败: {type(错误).__name__}: {错误}")
        return False


if __name__ == "__main__":
    print("===== 示例1：指定本地 Chrome 和 ChromeDriver =====")
    print(
        r'''驱动器对象 = zfx.谷歌填表.初始化_专家模式V2(
    浏览器路径=r"D:\Chrome\chrome.exe",
    驱动器路径=r"D:\ChromeDriver\chromedriver.exe",
)'''
    )

    print("\n===== 示例2：启动参数、实验选项和能力设置 =====")
    print(
        r'''驱动器对象 = zfx.谷歌填表.初始化_专家模式V2(
    浏览器路径=r"D:\Chrome\chrome.exe",
    驱动器路径=r"D:\ChromeDriver\chromedriver.exe",
    启动参数=["--headless=new", "--disable-gpu", "--incognito"],
    实验选项={
        "prefs": {"profile.managed_default_content_settings.images": 2},
        "excludeSwitches": ["enable-automation"],
    },
    能力设置={"goog:loggingPrefs": {"performance": "ALL"}},
)'''
    )

    print("\n===== 示例3：使用 Selenium Manager 自动寻找浏览器驱动 =====")
    print(
        r'''驱动器对象 = zfx.谷歌填表.初始化_专家模式V2(
    启动参数=["--headless=new", "--window-size=1280,900"],
)'''
    )

    print("\n===== 示例4：传入自己创建的 Options 和 Service =====")
    print(
        r'''from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

选项 = Options()
选项.page_load_strategy = "eager"
选项.enable_bidi = True

服务 = Service(
    executable_path=r"D:\ChromeDriver\chromedriver.exe",
    log_output=r"D:\日志\chromedriver.log",
)

驱动器对象 = zfx.谷歌填表.初始化_专家模式V2(
    浏览器选项=选项,
    服务对象=服务,
)'''
    )

    print("\n===== 示例5：加载扩展并配置 ChromeDriver 服务 =====")
    print(
        r'''驱动器对象 = zfx.谷歌填表.初始化_专家模式V2(
    浏览器路径=r"D:\Chrome\chrome.exe",
    驱动器路径=r"D:\ChromeDriver\chromedriver.exe",
    扩展路径=[r"D:\插件\插件1.crx", r"D:\插件\插件2.crx"],
    服务设置={
        "port": 0,
        "service_args": ["--verbose"],
        "log_output": r"D:\日志\chromedriver.log",
    },
)'''
    )

    print("\n===== 示例6：配置钩子、启动后处理和自定义驱动工厂 =====")
    print(
        r'''from selenium.webdriver.chrome.webdriver import WebDriver

def 最终配置(选项):
    选项.page_load_strategy = "eager"
    选项.enable_bidi = True
    选项.timeouts = {"pageLoad": 30000, "script": 30000}

def 启动后配置(驱动器):
    驱动器.set_window_size(1280, 900)

def 创建驱动器(**参数):
    print("即将创建自定义驱动器")
    return WebDriver(**参数)

驱动器对象 = zfx.谷歌填表.初始化_专家模式V2(
    浏览器路径=r"D:\Chrome\chrome.exe",
    驱动器路径=r"D:\ChromeDriver\chromedriver.exe",
    配置选项=最终配置,
    启动后执行=启动后配置,
    驱动器工厂=创建驱动器,
    失败时抛出异常=True,
)'''
    )
