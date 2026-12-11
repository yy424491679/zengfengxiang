from __future__ import annotations

from os import PathLike
from collections.abc import Iterable


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._解压 import 解压


def 按规则解压(压缩包路径: str | PathLike[str], 规则: str | Iterable[str], 目标目录: str | PathLike[str], *, 冲突处理: str = "报错", 最大解压字节数: int | None = None) -> list[str]:
    """只解压名称匹配通配模式的文件和目录。

    功能说明:
        先检查路径、同名冲突和选定文件大小，再在临时目录解码。包内及目标路径遇到链接或重解析点时报错。

    Args:
        压缩包路径 (str | PathLike): 要读取或更新的 ZIP 路径。
        规则 (str | Iterable[str]): 通配模式，如 *.ini、文档/。多条满足其一即可。
        目标目录 (str | PathLike): 解压文件的根目录，允许指定尚未创建的路径。
        冲突处理 (str): 遇到已有文件时填“报错”“跳过”或“覆盖”。默认报错。
        最大解压字节数 (int | None): 限制本次要写入的文件的总原始字节数。默认不设上限。

    Returns:
        list[str]: 实际写出的普通文件绝对路径；跳过项和目录不计入。
    """
    if 规则 is None:
        raise TypeError("请指定匹配规则")
    return 解压.执行(压缩包路径, 目标目录, 冲突处理, 最大解压字节数, 规则=规则)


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

        # 示例1：所有文本
        print(按规则解压(包, "*.txt", 根 / "一"))

        # 示例2：只提取指定目录
        print(按规则解压(包, "文档/", 根 / "二"))

        # 示例3：多种后缀
        print(按规则解压(包, ["*.ini", "*.txt"], 根 / "三"))

        # 示例4：没有匹配项
        print(按规则解压(包, "*.csv", 根 / "四"))

        # 示例5：错误的空模式
        try:
            按规则解压(包, "", 根 / "五")
        except ValueError as 错误:
            print("请检查", 错误)

        # 示例6：收集指定交接资料并输出相对路径
        目标 = 根 / "交接"
        交接 = 按规则解压(包, ["文档/*.txt", "编号.txt"], 目标)
        print([Path(项).relative_to(目标).as_posix() for 项 in 交接])
