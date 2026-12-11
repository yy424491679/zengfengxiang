import hashlib
from typing import Optional


def 计算文件SHA256(文件路径: str) -> Optional[str]:
    """分块读取文件，得到可以核对文件完整性的 SHA-256 十六进制摘要。

    功能说明:
        逐块读取文件字节后计算摘要，可比较两个文件的内容是否一致。

    Args:
        文件路径 (str): 要校验的文件。相对路径以当前工作目录为起点。

    Returns:
        Optional[str]: 成功返回 64 位小写十六进制字符串，文件不存在、无法读取或路径无效时返回 None。
        空文件也有有效摘要。每次最多读取 1 MiB，适用于大文件。

    Examples:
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
        print("示例1：查看订单文件")
        print(计算文件SHA256(文件))

        print("示例2：传入普通路径字符串")
        print(计算文件SHA256(str(文件)))

        print("示例3：检查空文件")
        print(计算文件SHA256(空文件))

        print("示例4：检查尚未生成的文件")
        print(计算文件SHA256(缺失))

        print("示例5：查看有多层扩展名的归档路径")
        print(计算文件SHA256(根目录 / "数据.tar.gz"))

        print("示例6：应用场景：为导出清单中的文件生成核对表")
        for 待查 in (文件, 空文件, 缺失):
            结果 = 计算文件SHA256(待查)
            print(待查.name, 结果)
