from __future__ import annotations

from os import PathLike
from zipfile import ZipFile


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._成员 import 成员索引


def 读取包内字节(压缩包路径: str | PathLike[str], 成员名: str) -> bytes:
    """直接读取包内文件的原始字节。

    功能说明:
        在读取前校验包内成员名称和文件类型。完整成员将进入内存，大文件可按名称解压到磁盘。

    Args:
        压缩包路径 (str | PathLike): 要读取或更新的 ZIP 路径。
        成员名 (str): 包内文件的完整相对路径，多级目录使用正斜线。

    Returns:
        bytes: 完整内容的原始字节。空文件得到 b''。
    """
    with ZipFile(压缩包路径) as 包:
        return 包.read(成员索引(包.infolist()).文件(成员名))


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from zipfile import ZipFile

    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        来源 = 根 / "项目"
        来源.mkdir()
        说明 = 来源 / "说明.txt"
        说明.write_text("版本一", encoding="utf-8")
        (来源 / "备注.log").write_text("已启动", encoding="utf-8")
        包 = 根 / "项目.zip"
        with ZipFile(包, "w") as 样本:
            样本.write(说明, "文档/说明.txt")
            样本.writestr("编号.txt", "A01")
            样本.writestr("空目录/", b"")

        # 示例1：读取原始数据
        print(读取包内字节(包, "编号.txt"))

        # 示例2：查看文件长度
        print(len(读取包内字节(包, "文档/说明.txt")))

        # 示例3：空文件
        with ZipFile(包, "a") as 样本:
            样本.writestr("空.bin", b"")
        print(读取包内字节(包, "空.bin"))

        # 示例4：缺失文件
        try:
            读取包内字节(包, "缺失.bin")
        except KeyError as 错误:
            print("无法读取", 错误)

        # 示例5：误选目录
        try:
            读取包内字节(包, "空目录/")
        except IsADirectoryError as 错误:
            print("无法读取", 错误)

        # 示例6：核对包内说明与本地原件
        import hashlib
        包内摘要 = hashlib.sha256(读取包内字节(包, "文档/说明.txt")).hexdigest()
        print("与原件一致", 包内摘要 == hashlib.sha256(说明.read_bytes()).hexdigest())
