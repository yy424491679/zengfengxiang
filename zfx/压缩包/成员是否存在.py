from __future__ import annotations

from os import PathLike
from zipfile import ZipFile


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._成员 import 成员索引


def 成员是否存在(压缩包路径: str | PathLike[str], 成员名: str) -> bool:
    """检查 ZIP 中是否有指定文件或目录。

    功能说明:
        在读取前校验包内成员名称和文件类型。此操作只读取目录信息。

    Args:
        压缩包路径 (str | PathLike): 要读取或更新的 ZIP 路径。
        成员名 (str): 文件或目录的完整相对路径。

    Returns:
        bool: 找到名称返回 True，包有效且没有该成员时返回 False。
    """
    名 = 成员索引.规范(成员名)
    with ZipFile(压缩包路径) as 包:
        索引 = 成员索引(包.infolist())
        return 名 in 索引.文件表 or 名 in 索引.目录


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

        # 示例1：根目录文件
        print(成员是否存在(包, "编号.txt"))

        # 示例2：多级文件
        print(成员是否存在(包, "文档/说明.txt"))

        # 示例3：隐含父目录
        print(成员是否存在(包, "文档/"))

        # 示例4：成员缺失
        print(成员是否存在(包, "缺少.ini"))

        # 示例5：空名称
        try:
            成员是否存在(包, "")
        except ValueError as 错误:
            print("无法读取", 错误)

        # 示例6：逐项核对交付要求
        for 必需 in ("编号.txt", "文档/说明.txt", "版本.json"):
            print(必需, "齐全" if 成员是否存在(包, 必需) else "需补齐")
