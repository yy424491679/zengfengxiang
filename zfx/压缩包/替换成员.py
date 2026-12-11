from __future__ import annotations

from os import PathLike


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._更新 import 更新


def 替换成员(压缩包路径: str | PathLike[str], 成员名: str, 来源路径: str | PathLike[str]) -> str:
    """用本地文件或目录替换 ZIP 里的已有成员。

    功能说明:
        更新在同目录临时 ZIP 中完成，校验名称冲突并复制保留成员后，再替换原包。

    Args:
        压缩包路径 (str | PathLike): 要读取或更新的 ZIP 路径。
        成员名 (str): 已有成员路径。选择目录时替换整棵子树。
        来源路径 (str | PathLike): 本机普通文件或目录的路径。目录中的子目录也会收录。

    Returns:
        str: 更新完成的 ZIP 绝对路径。
    """
    return 更新.执行(压缩包路径, "替换", 成员名, 来源路径)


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

        # 示例1：更新一份说明
        print(替换成员(包, "文档/说明.txt", 说明))

        # 示例2：换成零字节文件
        空 = 根 / "空.txt"
        空.touch()
        print(替换成员(包, "编号.txt", 空))

        # 示例3：找不到要替换的名称
        try:
            替换成员(包, "缺失", 说明)
        except KeyError as 错误:
            print("请检查", 错误)

        # 示例4：来源文件不存在
        try:
            替换成员(包, "编号.txt", 根 / "不存在")
        except FileNotFoundError as 错误:
            print("请检查", 错误)

        # 示例5：替换整套文档
        print(替换成员(包, "文档", 来源))

        # 示例6：验证更新后的交付编号
        新编号 = 根 / "新号.txt"
        新编号.write_bytes(b"A02")
        回执 = 替换成员(包, "编号.txt", 新编号)
        with ZipFile(回执) as 已更新:
            print(已更新.read("编号.txt").decode())
