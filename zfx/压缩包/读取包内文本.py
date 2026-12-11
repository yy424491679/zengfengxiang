from __future__ import annotations

from os import PathLike
from zipfile import ZipFile


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._成员 import 成员索引


def 读取包内文本(压缩包路径: str | PathLike[str], 成员名: str, *, 编码: str = "utf-8-sig") -> str:
    """直接读取指定成员并解码成字符串。

    功能说明:
        在读取前校验包内成员名称和文件类型。完整成员将进入内存，大文件可按名称解压到磁盘。

    Args:
        压缩包路径 (str | PathLike): 要读取或更新的 ZIP 路径。
        成员名 (str): 包内文件的完整相对路径，多级目录使用正斜线。
        编码 (str): 内容的字符编码，默认 UTF-8，自动略过已有的 UTF-8 BOM。

    Returns:
        str: 解码后的完整文件内容，空文件得到空字符串。
    """
    with ZipFile(压缩包路径) as 包:
        项 = 成员索引(包.infolist()).文件(成员名)
        return 包.read(项).decode(编码)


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

        # 示例1：读中文说明
        print(读取包内文本(包, "文档/说明.txt"))

        # 示例2：显式使用英文编码
        print(读取包内文本(包, "编号.txt", 编码="ascii"))

        # 示例3：空文本
        with ZipFile(包, "a") as 样本:
            样本.writestr("空.bin", b"")
        print(repr(读取包内文本(包, "空.bin")))

        # 示例4：缺少成员
        try:
            读取包内文本(包, "缺失.ini")
        except KeyError as 错误:
            print("无法读取", 错误)

        # 示例5：解码不匹配
        try:
            读取包内文本(包, "文档/说明.txt", 编码="ascii")
        except UnicodeDecodeError as 错误:
            print("无法读取", 错误)

        # 示例6：读出打包的 JSON 版本号
        import json
        with ZipFile(包, "a") as 样本:
            样本.writestr("版本.json", '{"version":"2.0"}')
        print(json.loads(读取包内文本(包, "版本.json"))["version"])
