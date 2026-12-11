from __future__ import annotations
import shutil
import sys
from pathlib import Path


def _获取PyInstaller命令() -> list[str]:
    """确定本机如何启动 PyInstaller。

    功能说明:
        找出运行打包工具的命令，优先使用系统路径或当前环境中的可执行文件。

    Returns:
        list[str]: 可作为 subprocess 参数开头的命令列表；找不到可执行文件时使用当前解释器的 -m PyInstaller。
    """
    pyinstaller路径 = shutil.which("pyinstaller")
    if pyinstaller路径:
        return [pyinstaller路径]

    scripts目录 = Path(sys.executable).resolve().parent / "Scripts"
    pyinstaller路径 = scripts目录 / "pyinstaller.exe"
    if pyinstaller路径.is_file():
        return [str(pyinstaller路径)]

    return [sys.executable, "-m", "PyInstaller"]


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        from unittest.mock import patch
        with patch.object(shutil, "which") as 查找, patch.object(sys, "executable", str(根目录 / "python.exe")):
            print("示例1：环境路径有工具")
            查找.return_value = str(根目录 / "pyinstaller.exe")
            print(_获取PyInstaller命令())

            print("示例2：包含空格的命令路径")
            查找.return_value = str(根目录 / "工具 目录" / "pyinstaller.exe")
            print(_获取PyInstaller命令())

            print("示例3：未找到独立程序")
            查找.return_value = None
            print(_获取PyInstaller命令())

            print("示例4：当前环境有 Scripts 入口")
            工具目录 = 根目录 / "Scripts"
            工具目录.mkdir()
            (工具目录 / "pyinstaller.exe").touch()
            print(_获取PyInstaller命令())

            print("示例5：入口文件移除后重新查询")
            (工具目录 / "pyinstaller.exe").unlink()
            print(_获取PyInstaller命令())

            print("示例6：应用场景：生成版本检查的命令列表")
            print(_获取PyInstaller命令() + ["--version"])
