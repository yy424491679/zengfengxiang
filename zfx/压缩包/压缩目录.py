from __future__ import annotations

from os import PathLike
from collections.abc import Iterable


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._创建 import 创建


def 压缩目录(目录路径: str | PathLike[str], 压缩包路径: str | PathLike[str], *, 保留顶层目录: bool = True, 排除规则: str | Iterable[str] = (), 覆盖: bool = False) -> str:
    """把整个目录及其空子目录压缩为 ZIP。

    功能说明:
        支持排除目录树和通配符。输出位于源目录时会跳过已有的目标包。

    Args:
        目录路径 (str | PathLike): 要递归归档的目录路径。
        压缩包路径 (str | PathLike): 新 ZIP 的保存路径。缺少的父目录会自动创建。
        保留顶层目录 (bool): True 使包内第一层使用原目录名；False 从目录内容开始。
        排除规则 (str | Iterable[str]): 需要跳过的名称或路径模式，例如 [".git/", "*.log"]。默认不排除。
        覆盖 (bool): True 允许替换已有压缩包。默认遇到同名文件时报错。

    Returns:
        str: 已完成 ZIP 的绝对路径。
    """
    return 创建.执行([目录路径], 压缩包路径, 排除规则, 覆盖, "目录", 保留顶层目录)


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

        # 示例1：保留项目目录名
        print(压缩目录(来源, 根 / "完整.zip"))

        # 示例2：从目录内容开始
        print(压缩目录(来源, 根 / "平铺.zip", 保留顶层目录=False))

        # 示例3：排除日志
        print(压缩目录(来源, 根 / "精简.zip", 排除规则="*.log"))

        # 示例4：空目录也可以打包
        空 = 根 / "空"
        空.mkdir()
        print(压缩目录(空, 根 / "空.zip"))

        # 示例5：缺少来源目录
        try:
            压缩目录(根 / "缺失", 根 / "不生成.zip")
        except NotADirectoryError as 错误:
            print("请检查来源", 错误)

        # 示例6：生成清洁发布包并核对目录结构
        结果 = 压缩目录(来源, 根 / "交付.zip", 保留顶层目录=False, 排除规则=["*.log", "__pycache__/"])
        with ZipFile(结果) as 交付:
            print("发布文件", 交付.namelist())
