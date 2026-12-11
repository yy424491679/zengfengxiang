from __future__ import annotations

from os import PathLike


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._更新 import 更新


def 添加成员(压缩包路径: str | PathLike[str], 来源路径: str | PathLike[str], *, 成员名: str | None = None) -> str:
    """向已有 ZIP 添加一个文件或整个目录。

    功能说明:
        更新在同目录临时 ZIP 中完成，校验名称冲突并复制保留成员后，再替换原包。

    Args:
        压缩包路径 (str | PathLike): 要读取或更新的 ZIP 路径。
        来源路径 (str | PathLike): 本机普通文件或目录的路径。目录中的子目录也会收录。
        成员名 (str | None): 新成员的包内路径；默认沿用来源名称。

    Returns:
        str: 更新完成的 ZIP 绝对路径。
    """
    return 更新.执行(压缩包路径, "添加", 成员名, 来源路径)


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

        # 示例1：沿用文件名
        print(添加成员(包, 说明))

        # 示例2：指定包内名称
        print(添加成员(包, 说明, 成员名="公告.txt"))

        # 示例3：放入子目录
        print(添加成员(包, 说明, 成员名="交付/介绍.txt"))

        # 示例4：拒绝覆盖同名成员
        try:
            添加成员(包, 说明, 成员名="编号.txt")
        except FileExistsError as 错误:
            print("请检查", 错误)

        # 示例5：来源文件缺失
        try:
            添加成员(包, 根 / "缺失.ini")
        except FileNotFoundError as 错误:
            print("请检查", 错误)

        # 示例6：把整套交付资料附到已有归档
        回执 = 添加成员(包, 来源, 成员名="提交资料")
        with ZipFile(回执) as 已更新:
            print([名 for 名 in 已更新.namelist() if 名.startswith("提交资料/")])
