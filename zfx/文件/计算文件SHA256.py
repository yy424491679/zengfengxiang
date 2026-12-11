import hashlib
from typing import Optional


def 计算文件SHA256(文件路径: str) -> Optional[str]:
    """读取文件的原始字节，计算 SHA-256 摘要。

    参数：
        文件路径：要校验的文件。相对路径以当前工作目录为起点。
    返回值：
        成功返回 64 位小写十六进制字符串，文件不存在、无法读取或路径无效时返回 None。
        空文件也有有效摘要。每次最多读取 1 MiB，适用于大文件。
    示例：
        >>> from zfx.文件 import 计算文件SHA256
        >>> from tempfile import TemporaryDirectory
        >>> from pathlib import Path
        >>> with TemporaryDirectory() as 目录:
        ...     文件 = Path(目录) / "示例.txt"
        ...     _ = 文件.write_bytes(b"abc")
        ...     计算文件SHA256(文件)
        'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
    """
    try:
        摘要 = hashlib.sha256()
        with open(文件路径, "rb") as 文件:
            for 块 in iter(lambda: 文件.read(1024 * 1024), b""):
                摘要.update(块)
        return 摘要.hexdigest()
    except (OSError, TypeError, ValueError):
        return None
