"""先完整写入同目录临时文件，再提交文本内容。"""

import os
import stat
import tempfile
from contextlib import contextmanager


@contextmanager
def 原子文本写入(目标, 编码):
    # 旧入口使用 open，会写入符号链接所指向的文件。
    目标 = os.path.realpath(目标)
    try:
        模式 = os.stat(目标).st_mode
    except FileNotFoundError:
        模式 = None
    if 模式 is not None:
        if not stat.S_ISREG(模式):
            raise OSError("目标不是普通文件")
        if not os.access(目标, os.W_OK):
            raise PermissionError("目标文件不可写")
    临时文件 = tempfile.NamedTemporaryFile(mode="w", encoding=编码, dir=os.path.dirname(目标),
                                         prefix=".zfx-", delete=False)
    try:
        with 临时文件:
            yield 临时文件
        if 模式 is not None:
            os.chmod(临时文件.name, stat.S_IMODE(模式))
        os.replace(临时文件.name, 目标)
    except BaseException:
        # 替换成功后临时名已释放；只在写入或提交失败时清理。
        try:
            os.unlink(临时文件.name)
        except FileNotFoundError:
            pass
        raise
