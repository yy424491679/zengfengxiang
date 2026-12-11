
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.配置文件"

from ._写入 import 写入配置


def 写配置项_ANSI(config文件路径: str, 节名称: str, 配置项名称: str, 值) -> bool:
    """将指定的配置项写入到以 ANSI 编码保存的配置文件中。

    功能说明:
        更新指定节中的键值，其他配置项保留，并按 ANSI 编码写回。

    Args:
        config文件路径 (str): 配置文件的完整路径。
            如果配置文件在当前工作目录中，可仅填写文件名（例如 "config.ini"）。
        节名称 (str): 要写入的节的名称（例如 'database'）。
        配置项名称 (str): 要写入的配置项名称（例如 'host'）。
        值 (object): 要写入的值，会自动转换为字符串。

    Returns:
        bool: 写入成功返回 True。
        - 写入失败返回 False，并打印错误信息。

    Notes:
        - 沿用本入口原有规则：值中的 #、; 当作普通字符，独立注释行予以保留。
        - 完整写入临时文件后再替换，写入失败时原文件仍可使用。
            - 如果配置文件位于当前工作目录，只需填写文件名即可，无需写绝对路径。
        - 写入时将使用 ANSI 编码（适用于 Windows 环境），Linux 环境请根据需要调整编码。

    Examples:
        写配置项_ANSI('config.ini', 'database', 'host', 'localhost')
    """
    return 写入配置(config文件路径, 节名称, 配置项名称, 值, "mbcs")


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
        print("示例1：更新已有配置")
        print(写配置项_ANSI(路径, "app", "mode", "release"))

        print("示例2：数字会保存为文本")
        print(写配置项_ANSI(路径, "app", "port", 9000))

        print("示例3：自动创建新的节")
        print(写配置项_ANSI(路径, "display", "theme", "light"))

        print("示例4：父目录缺失")
        print(写配置项_ANSI(根目录 / "缺少目录" / "app.ini", "app", "port", 80))

        print("示例5：原文件格式错误")
        损坏配置 = 根目录 / "错误.ini"
        损坏配置.write_text("invalid", encoding=编码)
        print(写配置项_ANSI(损坏配置, "app", "mode", "safe"))

        print("示例6：应用场景：保存多项启动设置并查看内容")
        for 键, 值 in {"port": 8080, "lang": "zh"}.items():
            print(写配置项_ANSI(路径, "app", 键, 值))
        print(路径.read_text(encoding=编码))
