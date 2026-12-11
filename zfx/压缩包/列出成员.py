from __future__ import annotations

from os import PathLike
from zipfile import ZipFile


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._成员 import 成员索引


def 列出成员(压缩包路径: str | PathLike[str]) -> list[str]:
    """按包内原顺序列出文件和目录。

    功能说明:
        在读取前校验包内成员名称和文件类型。此操作只读取目录信息。

    Args:
        压缩包路径 (str | PathLike): 要读取或更新的 ZIP 路径。

    Returns:
        list[str]: 显式登记的路径列表，目录结尾带 /。
    """
    with ZipFile(压缩包路径) as 包:
        索引 = 成员索引(包.infolist())
        return [名 + "/" if 名 in 索引.目录 else 名 for 名 in 索引.文件表]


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

        # 示例1：查看完整清单
        print(列出成员(包))

        # 示例2：只看文本文件
        print([名 for 名 in 列出成员(包) if 名.endswith(".txt")])

        # 示例3：只看目录
        print([名 for 名 in 列出成员(包) if 名.endswith("/")])

        # 示例4：缺少包文件
        try:
            列出成员(根 / "缺少.zip")
        except FileNotFoundError as 错误:
            print("无法读取", 错误)

        # 示例5：空包清单
        空包 = 根 / "空.zip"
        with ZipFile(空包, "w"):
            pass
        print(列出成员(空包))

        # 示例6：核对交付包必备文件
        需要 = {"文档/说明.txt", "编号.txt", "价格表.csv"}
        print("待补交", sorted(需要 - set(列出成员(包))))
