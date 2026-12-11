"""共享配置项写入流程，保留已有 UTF-8 文件的字节序标记。"""

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.配置文件"


from ._配置文档 import _文档


def 写入配置(路径, 节名称, 配置项名称, 值, 编码):
    """按给定编码更新一个 INI 配置项。

    功能说明:
        将一个配置项写入 INI 文件，可选择指定的文本编码并保留已有配置。

    Args:
        路径 (str | os.PathLike[str]): INI 配置文件路径。
        节名称 (str): 需要更新的 INI 小节。
        配置项名称 (str): 小节中要写入的配置键名。
        值 (object): 要写入的配置值，写入前转换为字符串。
        编码 (str): 用于读写文本的编码名称。

    Returns:
        bool: 新值成功写入时返回 True，读写文件或解析配置失败时返回 False。
    """
    try:
        if 节名称 == "DEFAULT":
            raise ValueError("旧入口不能直接设置 DEFAULT 节")
        with _文档.锁定(路径):
            文档 = _文档(路径, 编码, 可新建=True, 行尾注释=False)
            文档.更新(节名称, {配置项名称: 值})
            文档.提交()
        return True
    except Exception as 异常信息:
        print(f"写入配置文件失败：{异常信息}")
        return False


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
        编码 = "utf-8"
        print("示例1：新建配置")
        print(写入配置(路径, "app", "mode", "debug", 编码))

        print("示例2：修改已有键")
        print(写入配置(路径, "app", "mode", "safe", 编码))

        print("示例3：保存数值")
        print(写入配置(路径, "app", "port", 8080, 编码))

        print("示例4：非法编码名称")
        print(写入配置(路径, "app", "mode", "local", "不存在的编码"))

        print("示例5：父目录不存在")
        print(写入配置(根目录 / "无" / "a.ini", "app", "x", "y", 编码))

        print("示例6：应用场景：记录任务参数并检查保存结果")
        for 键, 值 in {"workers": 2, "retries": 3}.items():
            写入配置(路径, "task", 键, 值, 编码)
        print(路径.read_text(encoding=编码))
