from __future__ import annotations

from os import PathLike


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._创建 import 创建


def 压缩文件(文件路径: str | PathLike[str], 压缩包路径: str | PathLike[str], *, 成员名: str | None = None, 覆盖: bool = False) -> str:
    """将一个普通文件压缩为 ZIP。

    功能说明:
        同名目标默认报错。新包完整写好后才提交。

    Args:
        文件路径 (str | PathLike): 要归档的普通文件路径。
        压缩包路径 (str | PathLike): 新 ZIP 的保存路径。缺少的父目录会自动创建。
        成员名 (str | None): 包内名称，默认沿用文件名；可填写多层相对路径。
        覆盖 (bool): True 允许替换已有压缩包。默认遇到同名文件时报错。

    Returns:
        str: 已完成 ZIP 的绝对路径。
    """
    return 创建.执行([文件路径], 压缩包路径, (), 覆盖, "文件", 成员名=成员名)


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

        # 示例1：打包一份说明
        print(压缩文件(说明, 根 / "说明.zip"))

        # 示例2：自选包内位置
        print(压缩文件(说明, 根 / "分类.zip", 成员名="中文/说明.txt"))

        # 示例3：零字节文件
        空 = 根 / "空.txt"
        空.touch()
        print(压缩文件(空, 根 / "空.zip"))

        # 示例4：已有目标默认保护
        try:
            压缩文件(说明, 包)
        except FileExistsError as 错误:
            print("文件已存在", 错误)

        # 示例5：确认替换后打包
        print(压缩文件(说明, 包, 覆盖=True))

        # 示例6：分发独立版本说明
        回执 = 压缩文件(说明, 根 / "交付" / "版本.zip", 成员名="说明/版本.txt")
        with ZipFile(回执) as 已生成:
            print("交付的内容", 已生成.namelist())
