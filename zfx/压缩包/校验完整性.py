from __future__ import annotations

from os import PathLike
import lzma
import struct
import zlib
from zipfile import BadZipFile, ZipFile


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._成员 import 成员索引


def 校验完整性(压缩包路径: str | PathLike[str]) -> bool:
    """检查 ZIP 的成员名称、可读性及数据校验码。

    功能说明:
        会完整读取包内数据。路径不存在或系统拒绝读取时报告相应的文件系统错误。

    Args:
        压缩包路径 (str | PathLike): 要读取或更新的 ZIP 路径。

    Returns:
        bool: 全部成员可读且通过校验时返回 True；损坏、加密且未提供密码或含不支持的成员时返回 False。
    """
    try:
        with ZipFile(压缩包路径) as 包:
            成员索引(包.infolist())
            return 包.testzip() is None
    except (BadZipFile, EOFError, RuntimeError, ValueError, zlib.error, lzma.LZMAError, struct.error):
        return False
    except OSError as 错误:
        if 错误.errno is None and str(错误) == "Invalid data stream":
            return False
        raise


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

        # 示例1：核对普通包
        print(校验完整性(包))

        # 示例2：有效的空包
        空包 = 根 / "空.zip"
        with ZipFile(空包, "w"):
            pass
        print(校验完整性(空包))

        # 示例3：普通文本不是 ZIP
        print(校验完整性(说明))

        # 示例4：只收到一部分的下载
        半包 = 根 / "未完整.zip"
        半包.write_bytes(包.read_bytes()[:20])
        print(校验完整性(半包))

        # 示例5：找不到文件
        try:
            校验完整性(根 / "无.zip")
        except FileNotFoundError as 错误:
            print("文件缺失", 错误)

        # 示例6：发布前逐份检查并汇总
        待修复 = [文件.name for 文件 in 根.glob("*.zip") if not 校验完整性(文件)]
        print("待修复", 待修复)
