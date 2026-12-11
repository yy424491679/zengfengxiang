from __future__ import annotations

from os import PathLike
from collections.abc import Iterable


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._解压 import 解压


def 解压指定成员(压缩包路径: str | PathLike[str], 成员名: str | Iterable[str], 目标目录: str | PathLike[str], *, 冲突处理: str = "报错", 最大解压字节数: int | None = None) -> list[str]:
    """从 ZIP 解压指定文件或整棵子目录。

    功能说明:
        先检查路径、同名冲突和选定文件大小，再在临时目录解码。包内及目标路径遇到链接或重解析点时报错。

    Args:
        压缩包路径 (str | PathLike): 要读取或更新的 ZIP 路径。
        成员名 (str | Iterable[str]): 一个成员名或多个名称。目录会连同其后代一起处理。
        目标目录 (str | PathLike): 解压文件的根目录，允许指定尚未创建的路径。
        冲突处理 (str): 遇到已有文件时填“报错”“跳过”或“覆盖”。默认报错。
        最大解压字节数 (int | None): 限制本次要写入的文件的总原始字节数。默认不设上限。

    Returns:
        list[str]: 实际写出的普通文件绝对路径；跳过项和目录不计入。
    """
    if 成员名 is None:
        raise TypeError("请指定要解压的成员")
    return 解压.执行(压缩包路径, 目标目录, 冲突处理, 最大解压字节数, 名单=成员名)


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

        # 示例1：提取一个文件
        print(解压指定成员(包, "编号.txt", 根 / "一"))

        # 示例2：一次选择两个文件
        print(解压指定成员(包, ["编号.txt", "文档/说明.txt"], 根 / "二"))

        # 示例3：整个目录
        print(解压指定成员(包, "文档", 根 / "三"))

        # 示例4：找不到名称
        try:
            解压指定成员(包, "缺少.txt", 根 / "四")
        except KeyError as 错误:
            print("请检查", 错误)

        # 示例5：选择空目录
        print(解压指定成员(包, "空目录/", 根 / "五"))

        # 示例6：只取软件交接资料并统计大小
        路径表 = 解压指定成员(包, ["文档", "编号.txt"], 根 / "交接", 最大解压字节数=10000)
        print("交接字节数", sum(Path(项).stat().st_size for 项 in 路径表))
