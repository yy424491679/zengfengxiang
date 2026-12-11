from __future__ import annotations

from os import PathLike
from collections.abc import Iterable


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._创建 import 创建


def 压缩多个路径(路径列表: Iterable[str | PathLike[str]], 压缩包路径: str | PathLike[str], *, 排除规则: str | Iterable[str] = (), 覆盖: bool = False) -> str:
    """将不同目录中的一组文件和目录收进同一个 ZIP。

    功能说明:
        不同来源映射成同名成员时报告冲突。包内路径只保存相对位置。

    Args:
        路径列表 (Iterable[str | PathLike]): 来源清单，每项在包内保留自己的名称；空清单生成空包。
        压缩包路径 (str | PathLike): 新 ZIP 的保存路径。缺少的父目录会自动创建。
        排除规则 (str | Iterable[str]): 需要跳过的名称或路径模式，例如 [".git/", "*.log"]。默认不排除。
        覆盖 (bool): True 允许替换已有压缩包。默认遇到同名文件时报错。

    Returns:
        str: 新包的绝对路径。
    """
    if isinstance(路径列表, (str, PathLike)):
        raise TypeError("路径列表应为一组路径；单项可写成 [路径]")
    return 创建.执行(路径列表, 压缩包路径, 排除规则, 覆盖, "混合")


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

        # 示例1：收录一个文件
        print(压缩多个路径([说明], 根 / "单份.zip"))

        # 示例2：收录两个来源
        print(压缩多个路径([来源, 包], 根 / "组合.zip"))

        # 示例3：空清单
        print(压缩多个路径([], 根 / "空包.zip"))

        # 示例4：重复来源报错
        try:
            压缩多个路径([说明, 说明], 根 / "重复.zip")
        except ValueError as 错误:
            print(错误)

        # 示例5：从生成器收集
        print(压缩多个路径(来源.glob("*.txt"), 根 / "文本.zip"))

        # 示例6：集中归档项目和交接单
        交接 = 根 / "交接单.txt"
        交接.write_text("已核对", encoding="utf-8")
        产物 = 压缩多个路径([来源, 交接], 根 / "移交.zip", 排除规则=["*.log"])
        with ZipFile(产物) as 归档:
            print("已移交", 归档.namelist())
