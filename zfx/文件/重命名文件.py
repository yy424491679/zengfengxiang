
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.文件"

from ._安全移动 import 安全移动


def 重命名文件(原文件路径, 新文件路径, 是否覆盖=False):
    """重命名文件。

    功能说明:
        在支持重命名的位置更改文件名，默认保留已存在的目标文件。

    Args:
        原文件路径 (str | os.PathLike[str]): 当前文件路径。
        新文件路径 (str | os.PathLike[str]): 重命名后的文件路径。
        是否覆盖 (bool): 目标已存在时是否覆盖，默认为 ``False``。

    Returns:
        bool: 重命名成功时返回 ``True``，否则返回 ``False``。
        源文件不存在、源和目标是同一文件、或目标存在但未允许覆盖时返回 False。
        重命名适用于同一卷。跨卷移动请用“移动文件”。
    """
    return 安全移动(原文件路径, 新文件路径, 是否覆盖, 允许跨卷=False)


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
        print("示例1：把订单文件归档")
        print(重命名文件(文件, 根目录 / "第一份.txt"))

        print("示例2：已有目标，默认保留")
        try:
            print(重命名文件(空文件, 根目录 / "第一份.txt"))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例3：指定可覆盖的目标")
        覆盖源 = 根目录 / "覆盖源.txt"
        覆盖源.write_text("修订版", encoding="utf-8")
        try:
            print(重命名文件(覆盖源, 根目录 / "第一份.txt", True))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例4：源文件不存在")
        try:
            print(重命名文件(缺失, 根目录 / "第二份.txt"))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例5：目标的父目录不存在")
        try:
            print(重命名文件(根目录 / "第一份.txt", 根目录 / "未建目录" / "结果.txt"))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例6：应用场景：归档当天生成的两份报告")
        归档 = 根目录 / "日报"
        归档.mkdir()
        for 名称 in ("早班.txt", "晚班.txt"):
            来源 = 根目录 / 名称
            来源.write_text("交接记录", encoding="utf-8")
            重命名文件(来源, 归档 / 名称)
        print([项.name for 项 in sorted(归档.iterdir())])
