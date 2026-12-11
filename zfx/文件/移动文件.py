
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.文件"

from ._安全移动 import 安全移动


def 移动文件(源文件路径, 目标文件路径, 是否覆盖=False):
    """移动文件到目标位置。

    功能说明:
        允许跨盘移动；目标文件已存在时默认保留目标，需显式启用覆盖。

    Args:
        源文件路径 (str | os.PathLike[str]): 需要移动的文件路径。
        目标文件路径 (str | os.PathLike[str]): 移动后的目标文件路径。
        是否覆盖 (bool): 目标已存在时是否覆盖，默认为 ``False``。

    Returns:
        bool: 移动成功时返回 ``True``，否则返回 ``False``。
        源文件不存在、源和目标是同一文件、或目标存在但未允许覆盖时返回 False。
        跨卷移动先将源文件移入源目录旁的暂存区，复制成功后才替换目标。复制失败会尝试还原源文件。
        原路径已被其他任务占用或无权还原时，返回 False，两份文件均保留；可在源文件父目录下的
        “zfx-移动待恢复-”前缀目录中找回名为“原件”的文件。正常完成时该暂存目录自动清理。
    """
    return 安全移动(源文件路径, 目标文件路径, 是否覆盖, 允许跨卷=True)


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
        print(移动文件(文件, 根目录 / "第一份.txt"))

        print("示例2：已有目标，默认保留")
        try:
            print(移动文件(空文件, 根目录 / "第一份.txt"))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例3：指定可覆盖的目标")
        覆盖源 = 根目录 / "覆盖源.txt"
        覆盖源.write_text("修订版", encoding="utf-8")
        try:
            print(移动文件(覆盖源, 根目录 / "第一份.txt", True))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例4：源文件不存在")
        try:
            print(移动文件(缺失, 根目录 / "第二份.txt"))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例5：目标的父目录不存在")
        try:
            print(移动文件(根目录 / "第一份.txt", 根目录 / "未建目录" / "结果.txt"))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例6：应用场景：归档当天生成的两份报告")
        归档 = 根目录 / "日报"
        归档.mkdir()
        for 名称 in ("早班.txt", "晚班.txt"):
            来源 = 根目录 / 名称
            来源.write_text("交接记录", encoding="utf-8")
            移动文件(来源, 归档 / 名称)
        print([项.name for 项 in sorted(归档.iterdir())])
