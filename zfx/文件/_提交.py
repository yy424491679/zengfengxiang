import os


def _提交(源, 目标, 是否覆盖):
    """将暂存文件提交到它的最终位置。

    功能说明:
        把一份完整的暂存文件放到最终路径；覆盖开关决定是否可以替换已有文件。

    Args:
        源 (str | os.PathLike[str]): 待暂存或移动的源文件路径。
        目标 (str | os.PathLike[str]): 接收结果的目标路径。
        是否覆盖 (bool): 是否可以替换已经存在的目标文件。

    Returns:
        None: 成功提交后返回，错误由调用方处理。

    Raises:
        OSError: 文件不存在、已有目标不能替换或文件系统拒绝操作。
    """
    if 是否覆盖:
        os.replace(源, 目标)
    elif os.name == "nt" or (os.path.isdir(源) and not os.path.islink(源)):
        os.rename(源, 目标)
    else:
        # POSIX 的 rename 能替换已有目标；只对私有暂存目录中的原件使用链接后删除。
        os.link(源, 目标, follow_symlinks=False)
        os.unlink(源)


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
        print(_提交(文件, 根目录 / "第一份.txt", False))

        print("示例2：已有目标，默认保留")
        try:
            print(_提交(空文件, 根目录 / "第一份.txt", False))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例3：指定可覆盖的目标")
        覆盖源 = 根目录 / "覆盖源.txt"
        覆盖源.write_text("修订版", encoding="utf-8")
        try:
            print(_提交(覆盖源, 根目录 / "第一份.txt", True))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例4：源文件不存在")
        try:
            print(_提交(缺失, 根目录 / "第二份.txt", False))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例5：目标的父目录不存在")
        try:
            print(_提交(根目录 / "第一份.txt", 根目录 / "未建目录" / "结果.txt", False))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例6：应用场景：归档当天生成的两份报告")
        归档 = 根目录 / "日报"
        归档.mkdir()
        for 名称 in ("早班.txt", "晚班.txt"):
            来源 = 根目录 / 名称
            来源.write_text("交接记录", encoding="utf-8")
            _提交(来源, 归档 / 名称, False)
        print([项.name for 项 in sorted(归档.iterdir())])
