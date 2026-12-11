from __future__ import annotations

from os import PathLike
from zipfile import ZipFile


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._成员 import 成员索引


def 获取压缩包信息(压缩包路径: str | PathLike[str]) -> dict[str, int]:
    """汇总 ZIP 中的文件数、目录数及数据体积。

    功能说明:
        在读取前校验包内成员名称和文件类型。此操作只读取目录信息。

    Args:
        压缩包路径 (str | PathLike): 要读取或更新的 ZIP 路径。

    Returns:
        dict[str, int]: 文件数、目录数（含隐含目录）、原始字节数、压缩后字节数（不含 ZIP 结构开销）。
    """
    with ZipFile(压缩包路径) as 包:
        索引 = 成员索引(包.infolist())
        文件 = [项 for 名, 项 in 索引.文件表.items() if 名 not in 索引.目录]
        return {"文件数": len(文件), "目录数": len(索引.目录),
                "原始字节数": sum(项.file_size for 项 in 文件),
                "压缩后字节数": sum(项.compress_size for 项 in 文件)}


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

        # 示例1：查看摘要
        print(获取压缩包信息(包))

        # 示例2：只取文件数量
        print(获取压缩包信息(包)["文件数"])

        # 示例3：估算解压数据量
        print("字节", 获取压缩包信息(包)["原始字节数"])

        # 示例4：缺失包文件
        try:
            获取压缩包信息(根 / "无.zip")
        except FileNotFoundError as 错误:
            print("无法读取", 错误)

        # 示例5：检查空包
        空包 = 根 / "空.zip"
        with ZipFile(空包, "w"):
            pass
        print(获取压缩包信息(空包))

        # 示例6：生成交接报告
        摘要 = 获取压缩包信息(包)
        print("交付文件数", 摘要["文件数"], "目录数", 摘要["目录数"])
