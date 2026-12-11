from __future__ import annotations

from os import PathLike
from collections.abc import Iterable


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._更新 import 更新


def 删除成员(压缩包路径: str | PathLike[str], 成员名: str | Iterable[str]) -> str:
    """从 ZIP 中移除指定文件或目录。

    功能说明:
        更新在同目录临时 ZIP 中完成，校验名称冲突并复制保留成员后，再替换原包。

    Args:
        压缩包路径 (str | PathLike): 要读取或更新的 ZIP 路径。
        成员名 (str | Iterable[str]): 一个成员名或多个名称。目录会连同其后代一起处理。

    Returns:
        str: 更新完成的 ZIP 绝对路径。
    """
    return 更新.执行(压缩包路径, "删除", 成员名)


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

        # 示例1：移除一个空目录
        print(删除成员(包, "空目录/"))

        # 示例2：空清单
        print(删除成员(包, []))

        # 示例3：名称缺失
        try:
            删除成员(包, "无.csv")
        except KeyError as 错误:
            print("请检查", 错误)

        # 示例4：危险路径
        try:
            删除成员(包, "../编号.txt")
        except ValueError as 错误:
            print("请检查", 错误)

        # 示例5：批量操作先检查所有名称
        try:
            删除成员(包, ["编号.txt", "缺少.txt"])
        except KeyError as 错误:
            print("请检查", 错误)

        # 示例6：清理旧资料并核对剩余文件
        回执 = 删除成员(包, ["文档", "编号.txt"])
        with ZipFile(回执) as 已更新:
            print("剩余成员", 已更新.namelist())
