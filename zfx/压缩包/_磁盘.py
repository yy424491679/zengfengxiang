"""ZIP 在本机文件系统中的提交和链接检查。"""

import hashlib
import os
import stat
import tempfile
from contextlib import contextmanager
from pathlib import Path

from ..文件._提交 import _提交


class 磁盘:
    @staticmethod
    @contextmanager
    def 互斥(目标):
        # 锁独立于被原子替换的归档，进程异常退出时由操作系统释放。
        # 使用固定数量的锁槽，避免长期打包生成无限增长的锁文件。
        名称 = os.path.normcase(str(目标))
        槽 = hashlib.sha256(os.fsencode(名称)).hexdigest()[:2]
        用户 = str(os.getuid()) if hasattr(os, "getuid") else "user"
        锁目录 = Path(tempfile.gettempdir()).resolve() / ("zfx-zip-locks-" + 用户)
        锁目录.mkdir(mode=0o700, exist_ok=True)
        锁路径 = 锁目录 / 槽
        磁盘.检查链接(锁路径)
        if hasattr(os, "getuid") and 锁目录.stat().st_uid != os.getuid():
            raise PermissionError(f"临时锁目录所有者异常：{锁目录}")
        标志 = os.O_RDWR | os.O_CREAT | getattr(os, "O_NOFOLLOW", 0)
        with os.fdopen(os.open(锁路径, 标志, 0o600), "r+b") as 文件:
            if os.name == "nt":
                import msvcrt
                # 遇到同一位置正在更新时至多等待系统默认的十次重试。
                msvcrt.locking(文件.fileno(), msvcrt.LK_LOCK, 1)
                try:
                    yield
                finally:
                    msvcrt.locking(文件.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(文件, fcntl.LOCK_EX)
                try:
                    yield
                finally:
                    fcntl.flock(文件, fcntl.LOCK_UN)

    @staticmethod
    def 路径(值):
        if not os.fspath(值):
            raise ValueError("路径不能为空")
        路 = Path(值).absolute()
        if ".." in 路.parts:
            磁盘.检查链接(路)
        return Path(os.path.abspath(路))

    @staticmethod
    def 检查链接(路):
        for 项 in (*reversed(路.parents), 路):
            try:
                状态 = 项.lstat()
            except FileNotFoundError:
                continue
            if stat.S_ISLNK(状态.st_mode) or getattr(状态, "st_file_attributes", 0) & 0x400:
                raise ValueError(f"不处理符号链接或重解析点：{项}")

    @staticmethod
    def 校验文件(路):
        磁盘.检查链接(路)
        if not stat.S_ISREG(路.stat().st_mode):
            raise ValueError(f"需要普通文件：{路}")

    @staticmethod
    @contextmanager
    def 暂存(目标, 覆盖):
        磁盘.检查链接(目标)
        if 目标.exists():
            if not 覆盖:
                raise FileExistsError(目标)
            磁盘.校验文件(目标)
        目标.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=目标.parent, prefix=".zfx-zip-", delete=False) as 文件:
            临时 = Path(文件.name)
        try:
            yield 临时
            磁盘.检查链接(目标)
            _提交(临时, 目标, 覆盖)
        finally:
            临时.unlink(missing_ok=True)
