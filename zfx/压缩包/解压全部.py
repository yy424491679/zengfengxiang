from __future__ import annotations

from os import PathLike


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._解压 import 解压


def 解压全部(压缩包路径: str | PathLike[str], 目标目录: str | PathLike[str], *, 冲突处理: str = "报错", 最大解压字节数: int | None = None) -> list[str]:
    """解压整个 ZIP 并保留原目录结构。

    功能说明:
        先检查路径、同名冲突和选定文件大小，再在临时目录解码。包内及目标路径遇到链接或重解析点时报错。

    Args:
        压缩包路径 (str | PathLike): 要读取或更新的 ZIP 路径。
        目标目录 (str | PathLike): 解压文件的根目录，允许指定尚未创建的路径。
        冲突处理 (str): 遇到已有文件时填“报错”“跳过”或“覆盖”。默认报错。
        最大解压字节数 (int | None): 限制本次要写入的文件的总原始字节数。默认不设上限。

    Returns:
        list[str]: 实际写出的普通文件绝对路径；跳过项和目录不计入。
    """
    return 解压.执行(压缩包路径, 目标目录, 冲突处理, 最大解压字节数)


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

        # 示例1：解到新目录
        print(解压全部(包, 根 / "解包"))

        # 示例2：遇到已有文件
        try:
            解压全部(包, 根 / "解包")
        except FileExistsError as 错误:
            print("请检查", 错误)

        # 示例3：跳过现有文件
        print(解压全部(包, 根 / "解包", 冲突处理="跳过"))

        # 示例4：更新现有目录
        print(解压全部(包, 根 / "解包", 冲突处理="覆盖"))

        # 示例5：设置大小上限
        try:
            解压全部(包, 根 / "受限", 最大解压字节数=1)
        except ValueError as 错误:
            print("请检查", 错误)

        # 示例6：解包并列出需要校对的文本
        写出 = 解压全部(包, 根 / "验收", 最大解压字节数=10000)
        print([Path(路径).name for 路径 in 写出 if 路径.endswith(".txt")])
