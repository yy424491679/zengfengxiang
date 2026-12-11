"""文件移动与重命名的提交步骤。"""

import errno
import os
import shutil
import tempfile
from contextlib import contextmanager


def _提交(源, 目标, 是否覆盖):
    if 是否覆盖:
        os.replace(源, 目标)
    elif os.name == "nt" or (os.path.isdir(源) and not os.path.islink(源)):
        os.rename(源, 目标)
    else:
        # POSIX 的 rename 能替换已有目标；只对私有暂存目录中的原件使用链接后删除。
        os.link(源, 目标, follow_symlinks=False)
        os.unlink(源)


@contextmanager
def _保管原件(源):
    """将源移到同卷私有目录，后续清理始终针对这份原件。"""
    保管目录 = tempfile.mkdtemp(prefix="zfx-移动待恢复-", dir=os.path.dirname(os.path.abspath(源)))
    原件 = os.path.join(保管目录, "原件")
    try:
        os.rename(源, 原件)
        yield 原件
    finally:
        if os.path.lexists(原件) and not os.path.lexists(源):
            try:
                _提交(原件, 源, False)
            except OSError:
                # 原路径被其他任务占用或无法写回时，两份数据均保留，供调用方恢复。
                pass
        if not os.path.lexists(原件):
            os.rmdir(保管目录)


def _跨卷错误(错误):
    return 错误.errno == errno.EXDEV or getattr(错误, "winerror", None) == 17


def _跨卷移动(原件, 目标, 是否覆盖):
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


def 安全移动(源, 目标, 是否覆盖, 允许跨卷):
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
