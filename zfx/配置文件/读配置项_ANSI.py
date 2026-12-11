import os
import configparser


def 读配置项_ANSI(config文件路径: str, 节名称: str, 配置项名称: str, 默认值=None) -> str:
    """从以 ANSI 编码保存的配置文件中读取指定配置项的值。

    功能说明:
        按 ANSI 编码查询 INI 文件中的节和键，找不到时使用指定的默认值。

    Args:
        config文件路径 (str): 配置文件的完整路径。
            如果配置文件在当前工作目录中，可仅填写文件名（例如 "config.ini"）。
        节名称 (str): 要读取的节的名称（例如 'database'）。
        配置项名称 (str): 要读取的配置项名称（例如 'host'）。
        默认值 (object): 如果节或配置项不存在，则返回的默认值（默认为 None）。

    Returns:
        object: 存在时返回配置值字符串；读取失败或不存在时原样返回默认值，未指定时返回 None。

    Notes:
        - 值中的 #、; 当作普通字符；%(键名)s 可引用同节或 DEFAULT 中的键。
        - 该函数使用 Windows 下的 mbcs 编码（ANSI）读取配置文件。
        - 配置文件在当前工作目录中时，只需填写文件名。

    Examples:
        值 = 读配置项_ANSI('config.ini', 'database', 'host')
    """
    try:
        if not os.path.exists(config文件路径):
            print(f"配置文件不存在：{config文件路径}")
            return 默认值

        config = configparser.ConfigParser()
        config.read(config文件路径, encoding='mbcs')  # ANSI 关键在这里

        if config.has_section(节名称) and config.has_option(节名称, 配置项名称):
            return config.get(节名称, 配置项名称)

        return 默认值

    except Exception as 异常信息:
        print(f"读取配置文件失败：{异常信息}")
        return 默认值


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        文件 = 根目录 / "订单.txt"
        文件.write_text("已付款\n", encoding="utf-8")
        空文件 = 根目录 / "空.txt"
        空文件.touch()
        缺失 = 根目录 / "不存在.txt"
        路径 = 根目录 / "设置.ini"
        import os
        编码 = "mbcs"
        if os.name != "nt":
            print("ANSI 示例使用 Windows 系统代码页。")
            raise SystemExit(0)
        路径.write_text("[app]\nmode=debug\nport=8000\n", encoding=编码)
        print("示例1：读取应用模式")
        print(读配置项_ANSI(路径, "app", "mode"))

        print("示例2：值以字符串返回")
        print(读配置项_ANSI(路径, "app", "port"))

        print("示例3：使用大写选项名")
        print(读配置项_ANSI(路径, "app", "MODE"))

        print("示例4：缺少选项时使用默认值")
        print(读配置项_ANSI(路径, "app", "lang", "zh"))

        print("示例5：文件不存在时使用默认值")
        print(读配置项_ANSI(缺失, "app", "mode", "safe"))

        print("示例6：应用场景：整理应用的启动参数")
        启动参数 = {键: 读配置项_ANSI(路径, "app", 键, 默认) for 键, 默认 in [("mode", "safe"), ("port", "8080"), ("lang", "zh")]}
        print(启动参数)
