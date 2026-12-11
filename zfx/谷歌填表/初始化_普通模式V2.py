import os

from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.webdriver import WebDriver


def 初始化_普通模式V2(浏览器路径, 驱动器路径, 启动参数=None):
    """初始化 Chrome 浏览器并返回浏览器驱动对象。

    功能说明:
        初始化 Chrome 浏览器并返回浏览器驱动对象。

    Args:
        浏览器路径 (str | None): Chrome 可执行文件路径。
        驱动器路径 (str | None): ChromeDriver 可执行文件路径。
        启动参数 (str | list[str] | tuple[str, ...] | None): 单个启动参数、字符串列表、字符串元组或 None。

    Returns:
        WebDriver | Literal[False]: 成功返回可继续操作页面的 Chrome 驱动；初始化失败时返回 False。

    Examples:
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


if __name__ == "__main__":
    import sys
    from unittest.mock import Mock, patch

    from pathlib import Path
    from tempfile import TemporaryDirectory

    # 模拟构造器不会启动程序。真实使用时，把这两个路径改为实际的浏览器和驱动文件。
    会话 = Mock()
    会话.title = "图书清单"
    with TemporaryDirectory() as 临时目录:
        浏览器路径 = str(Path(临时目录) / "chrome.exe")
        驱动路径 = str(Path(临时目录) / "chromedriver.exe")
        Path(浏览器路径).touch()
        Path(驱动路径).touch()

        # 示例1：以默认选项获取会话
        with patch.object(sys.modules[__name__], "WebDriver", return_value=会话):
            print(初始化_普通模式V2(浏览器路径, 驱动路径) is 会话)

        # 示例2：配置无头模式
        with patch.object(sys.modules[__name__], "WebDriver", return_value=会话) as 构造:
            初始化_普通模式V2(浏览器路径, 驱动路径, 启动参数=["--headless"])
            print(构造.call_args.kwargs["options"].arguments)

        # 示例3：传入空的启动参数
        with patch.object(sys.modules[__name__], "WebDriver", return_value=会话):
            print(初始化_普通模式V2(浏览器路径, 驱动路径, 启动参数=[]) is 会话)

        # 示例4：参数类型不符合要求
        with patch.object(sys.modules[__name__], "WebDriver", return_value=会话):
            print(初始化_普通模式V2(浏览器路径, 驱动路径, 启动参数=123))

        # 示例5：浏览器构造失败
        with patch.object(sys.modules[__name__], "WebDriver", side_effect=RuntimeError("模拟启动失败")):
            print(初始化_普通模式V2(浏览器路径, 驱动路径))

        # 示例6：启动模拟会话，检查页面并释放对象
        with patch.object(sys.modules[__name__], "WebDriver", return_value=会话):
            页面 = 初始化_普通模式V2(浏览器路径, 驱动路径, 启动参数=["--headless", "--window-size=1024,768"])
            if 页面:
                try:
                    页面.get("https://example.org/books")
                    print("栏目", 页面.title)
                finally:
                    页面.quit()
