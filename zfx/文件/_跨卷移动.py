
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.文件"

import os
import shutil
import tempfile


def _跨卷移动(原件, 目标, 是否覆盖):
    """通过目标磁盘上的临时文件执行跨盘移动。

    功能说明:
        把已暂存的原件复制到目标磁盘并提交，提交成功后清理复制所用的原件。

    Args:
        原件 (str | os.PathLike[str]): 暂存中的原文件路径。
        目标 (str | os.PathLike[str]): 接收结果的目标路径。
        是否覆盖 (bool): 是否可以替换已经存在的目标文件。

    Returns:
        None: 成功提交并清理原件后返回。

    Raises:
        OSError: 复制、提交或删除源文件失败。
    """
    # 沿用原安全移动模块提供的提交入口，包括调用方为该入口安装的替身。
    from ._安全移动 import _提交

    目标目录 = os.path.dirname(os.path.abspath(目标))
    with tempfile.TemporaryDirectory(dir=目标目录) as 暂存目录:
        暂存文件 = os.path.join(暂存目录, "内容")
        if os.path.isdir(原件) and not os.path.islink(原件):
            shutil.copytree(原件, 暂存文件, symlinks=True)
            _提交(暂存文件, 目标, 是否覆盖)
            shutil.rmtree(原件)
        else:
            原状态 = os.lstat(原件)
            shutil.copy2(原件, 暂存文件, follow_symlinks=False)
            现状态 = os.lstat(原件)
            if (原状态.st_size, 原状态.st_mtime_ns) != (现状态.st_size, 现状态.st_mtime_ns):
                raise OSError("复制过程中源文件内容发生变化")
            _提交(暂存文件, 目标, 是否覆盖)
            os.unlink(原件)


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
        print(_跨卷移动(文件, 根目录 / "第一份.txt", False))

        print("示例2：已有目标，默认保留")
        try:
            print(_跨卷移动(空文件, 根目录 / "第一份.txt", False))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例3：指定可覆盖的目标")
        覆盖源 = 根目录 / "覆盖源.txt"
        覆盖源.write_text("修订版", encoding="utf-8")
        try:
            print(_跨卷移动(覆盖源, 根目录 / "第一份.txt", True))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例4：源文件不存在")
        try:
            print(_跨卷移动(缺失, 根目录 / "第二份.txt", False))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例5：目标的父目录不存在")
        try:
            print(_跨卷移动(根目录 / "第一份.txt", 根目录 / "未建目录" / "结果.txt", False))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例6：应用场景：归档当天生成的两份报告")
        归档 = 根目录 / "日报"
        归档.mkdir()
        for 名称 in ("早班.txt", "晚班.txt"):
            来源 = 根目录 / 名称
            来源.write_text("交接记录", encoding="utf-8")
            _跨卷移动(来源, 归档 / 名称, False)
        print([项.name for 项 in sorted(归档.iterdir())])
