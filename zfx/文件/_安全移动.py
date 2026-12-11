
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.文件"

# 保留旧版脚本可以从本模块导入的辅助名称。
import errno
import os
import shutil
import tempfile
from contextlib import contextmanager
from ._提交 import _提交
from ._保管原件 import _保管原件
from ._跨卷错误 import _跨卷错误
from ._跨卷移动 import _跨卷移动


def 安全移动(源, 目标, 是否覆盖, 允许跨卷):
    """在允许的条件下移动已有文件。

    功能说明:
        将文件移动到新位置。两个位置位于不同磁盘时可先复制到目标盘，复制完整后再提交。

    Args:
        源 (str | os.PathLike[str]): 待暂存或移动的源文件路径。
        目标 (str | os.PathLike[str]): 接收结果的目标路径。
        是否覆盖 (bool): 是否可以替换已经存在的目标文件。
        允许跨卷 (bool): 允许在源和目标不在同一磁盘时使用复制再提交的方式。

    Returns:
        bool: 成功移动返回 True，原件不存在、目标冲突或无法完成移动时返回 False。
    """
    try:
        if not os.path.lexists(源):
            return False
        if os.path.lexists(目标):
            if not 是否覆盖 or (os.path.isdir(目标) and not os.path.islink(目标)):
                return False
            if os.path.normcase(os.path.abspath(源)) == os.path.normcase(os.path.abspath(目标)):
                return False
            if os.path.exists(源) and os.path.exists(目标) and os.path.samefile(源, 目标):
                return False

        # Windows 的非覆盖重命名、以及允许覆盖的同卷替换都能在一个系统调用内完成。
        试过同卷 = os.name == "nt" or 是否覆盖
        if 试过同卷:
            try:
                _提交(源, 目标, 是否覆盖)
                return True
            except OSError as 错误:
                if not 允许跨卷 or not _跨卷错误(错误):
                    raise

        # 长时间复制或 POSIX 的链接提交之前先认领原件，避免误删随后创建的同名文件。
        if os.path.isdir(源) and not os.path.islink(源):
            源路径 = os.path.realpath(源)
            目标路径 = os.path.realpath(目标)
            if os.path.splitdrive(源路径)[0].lower() == os.path.splitdrive(目标路径)[0].lower():
                if os.path.commonpath([源路径, 目标路径]) == 源路径:
                    return False
        with _保管原件(源) as 原件:
            if not 试过同卷:
                try:
                    _提交(原件, 目标, 是否覆盖)
                    return True
                except OSError as 错误:
                    if not 允许跨卷 or not _跨卷错误(错误):
                        raise
            _跨卷移动(原件, 目标, 是否覆盖)
        return True
    except Exception:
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
        print("示例1：把订单文件归档")
        print(安全移动(文件, 根目录 / "第一份.txt", False, True))

        print("示例2：已有目标，默认保留")
        try:
            print(安全移动(空文件, 根目录 / "第一份.txt", False, True))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例3：指定可覆盖的目标")
        覆盖源 = 根目录 / "覆盖源.txt"
        覆盖源.write_text("修订版", encoding="utf-8")
        try:
            print(安全移动(覆盖源, 根目录 / "第一份.txt", True, True))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例4：源文件不存在")
        try:
            print(安全移动(缺失, 根目录 / "第二份.txt", False, True))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例5：目标的父目录不存在")
        try:
            print(安全移动(根目录 / "第一份.txt", 根目录 / "未建目录" / "结果.txt", False, True))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例6：应用场景：归档当天生成的两份报告")
        归档 = 根目录 / "日报"
        归档.mkdir()
        for 名称 in ("早班.txt", "晚班.txt"):
            来源 = 根目录 / 名称
            来源.write_text("交接记录", encoding="utf-8")
            安全移动(来源, 归档 / 名称, False, True)
        print([项.name for 项 in sorted(归档.iterdir())])
