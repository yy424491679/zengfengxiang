from __future__ import annotations

import ast
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import tokenize
from pathlib import Path
from typing import Iterable


def 判断是否为界面程序(脚本路径: str) -> bool:
    """根据源码导入内容，粗略判断 Python 脚本是否为 GUI 界面程序。

    功能说明:
        - 用于辅助 PyInstaller 打包时自动决定是否隐藏 DOS 黑框。
        - 如果源码里导入了常见 GUI 框架，就返回 True。
        - 判断失败时返回 False，不影响正常打包。

    常见识别框架:
        - tkinter、PyQt5、PyQt6、PySide2、PySide6、wx、kivy、customtkinter、PySimpleGUI、dearpygui、flet、ttkbootstrap。

    参数
        脚本路径: 要检测的 Python 脚本路径。

    返回值
        像 GUI 程序时返回 ``True``；否则返回 ``False``。
    """
    界面模块集合 = {
        "tkinter",
        "PyQt5",
        "PyQt6",
        "PySide2",
        "PySide6",
        "wx",
        "kivy",
        "customtkinter",
        "PySimpleGUI",
        "dearpygui",
        "flet",
        "ttkbootstrap",
    }

    try:
        with tokenize.open(脚本路径) as 源码文件:
            源码 = 源码文件.read()
        语法树 = ast.parse(源码)
    except Exception:
        return False

    for 节点 in ast.walk(语法树):
        if isinstance(节点, ast.Import):
            for 别名 in 节点.names:
                主模块名 = 别名.name.split(".", 1)[0]
                if 主模块名 in 界面模块集合:
                    return True
        elif isinstance(节点, ast.ImportFrom) and 节点.module:
            主模块名 = 节点.module.split(".", 1)[0]
            if 主模块名 in 界面模块集合:
                return True

    return False


def _整理字符串列表(值: str | Iterable[str] | None) -> list[str]:
    """把字符串、字符串列表或空值整理为字符串列表。"""
    if 值 is None:
        return []
    if isinstance(值, str):
        值 = 值.strip()
        return [值] if 值 else []

    结果: list[str] = []
    for 项目 in 值:
        文本 = str(项目).strip()
        if 文本:
            结果.append(文本)
    return 结果


def _生成附加文件参数(附加文件: dict[str, str] | Iterable[tuple[str, str]] | None) -> list[str]:
    """生成 PyInstaller 的 --add-data 参数。"""
    if not 附加文件:
        return []

    分隔符 = ";" if os.name == "nt" else ":"
    参数列表: list[str] = []
    文件项目 = 附加文件.items() if isinstance(附加文件, dict) else 附加文件

    for 源路径, 目标目录 in 文件项目:
        源文件 = Path(源路径).expanduser().resolve()
        if not 源文件.exists():
            raise FileNotFoundError(f"找不到附加文件或目录: {源文件}")

        目标 = str(目标目录).strip()
        if not 目标:
            raise ValueError(f"附加文件 {源文件} 的目标目录不能为空")

        参数列表.extend(["--add-data", f"{源文件}{分隔符}{目标}"])

    return 参数列表


def _获取PyInstaller命令() -> list[str]:
    """获取当前 Python 环境可用的 PyInstaller 调用命令。"""
    pyinstaller路径 = shutil.which("pyinstaller")
    if pyinstaller路径:
        return [pyinstaller路径]

    scripts目录 = Path(sys.executable).resolve().parent / "Scripts"
    pyinstaller路径 = scripts目录 / "pyinstaller.exe"
    if pyinstaller路径.is_file():
        return [str(pyinstaller路径)]

    return [sys.executable, "-m", "PyInstaller"]


def _封装代码(
    脚本路径: str,
    *,
    单文件: bool,
    输出目录: str | None = None,
    程序名称: str | None = None,
    图标路径: str | None = None,
    控制台模式: str = "自动",
    附加文件: dict[str, str] | Iterable[tuple[str, str]] | None = None,
    隐藏导入: str | Iterable[str] | None = None,
    排除模块: str | Iterable[str] | None = None,
    额外参数: str | Iterable[str] | None = None,
    清理缓存: bool = True,
    覆盖输出: bool = True,
    显示命令: bool = True,
) -> str | None:
    """普通目录编译和独立编译共用的 PyInstaller 内部实现。"""
    try:
        脚本 = Path(脚本路径).expanduser().resolve()
        if not 脚本.is_file():
            print(f"打包失败: 找不到脚本文件 {脚本}")
            return None
        if 脚本.suffix.lower() != ".py":
            print(f"打包失败: 只支持 .py 文件，当前文件为 {脚本.name}")
            return None

        输出 = Path(输出目录).expanduser().resolve() if 输出目录 else Path.home() / "Desktop"
        输出.mkdir(parents=True, exist_ok=True)

        名称 = (程序名称 or 脚本.stem).strip()
        if 名称.lower().endswith(".exe"):
            名称 = 名称[:-4].rstrip()
        if not 名称 or Path(名称).name != 名称 or 名称 in {".", ".."}:
            print("打包失败: 程序名称不能为空或包含路径分隔符")
            return None

        可执行文件名 = f"{名称}.exe" if os.name == "nt" else 名称
        输出目标 = 输出 / 可执行文件名 if 单文件 else 输出 / 名称
        exe路径 = 输出目标 if 单文件 else 输出目标 / 可执行文件名

        if 输出目标.exists() and not 覆盖输出:
            print(f"打包失败: 输出目标已存在，且未允许覆盖: {输出目标}")
            return None

        命令 = _获取PyInstaller命令()
        命令.extend(["--onefile" if 单文件 else "--onedir", "--distpath", str(输出)])

        if 覆盖输出:
            命令.append("--noconfirm")
        if 清理缓存:
            命令.append("--clean")

        with tempfile.TemporaryDirectory() as 临时目录:
            命令.extend(["--workpath", 临时目录, "--specpath", 临时目录])

            控制台模式 = 控制台模式.strip()
            if 控制台模式 not in {"自动", "隐藏", "显示"}:
                print('打包失败: 控制台模式只能是 "自动"、"隐藏"、"显示"')
                return None

            if 控制台模式 == "自动":
                是否隐藏控制台 = 判断是否为界面程序(str(脚本))
            else:
                是否隐藏控制台 = 控制台模式 == "隐藏"

            命令.append("--noconsole" if 是否隐藏控制台 else "--console")

            if 名称:
                命令.extend(["--name", 名称])
            if 图标路径:
                图标 = Path(图标路径).expanduser().resolve()
                if not 图标.is_file():
                    print(f"打包失败: 找不到图标文件 {图标}")
                    return None
                命令.extend(["--icon", str(图标)])

            命令.extend(_生成附加文件参数(附加文件))

            for 模块名 in _整理字符串列表(隐藏导入):
                命令.extend(["--hidden-import", 模块名])
            for 模块名 in _整理字符串列表(排除模块):
                命令.extend(["--exclude-module", 模块名])
            for 参数 in _整理字符串列表(额外参数):
                命令.append(参数)

            命令.append(str(脚本))

            if 显示命令:
                print("===== PyInstaller 命令 =====")
                print(subprocess.list2cmdline(命令) if os.name == "nt" else shlex.join(命令))
                print()

            打包模式 = "独立单文件" if 单文件 else "普通目录"
            print(f"===== 开始打包（{打包模式}） =====")
            subprocess.run(命令, check=True, cwd=str(脚本.parent))

        if exe路径.is_file():
            print(f"\n打包成功: {exe路径}")
            return str(exe路径)

        print(f"\n打包可能成功，但未找到预期可执行文件: {exe路径}")
        return None
    except subprocess.CalledProcessError as 错误:
        print(f"\n打包失败: PyInstaller 返回错误码 {错误.returncode}")
        return None
    except Exception as 错误:
        print(f"\n打包失败: {错误}")
        return None


def 封装代码_独立编译V3(
    脚本路径: str,
    输出目录: str | None = None,
    程序名称: str | None = None,
    图标路径: str | None = None,
    控制台模式: str = "自动",
    附加文件: dict[str, str] | Iterable[tuple[str, str]] | None = None,
    隐藏导入: str | Iterable[str] | None = None,
    排除模块: str | Iterable[str] | None = None,
    额外参数: str | Iterable[str] | None = None,
    清理缓存: bool = True,
    覆盖输出: bool = True,
    显示命令: bool = True,
) -> str | None:
    """使用 PyInstaller 把 Python 脚本打包成独立单文件可执行程序。

    功能说明:
        - 使用 ``--onefile`` 模式生成单个独立 EXE，默认输出到桌面。
        - 支持自动识别 GUI 程序，自动隐藏运行时 DOS 黑框。
        - 支持手动选择显示或隐藏控制台。
        - 支持程序名称、图标、附加资源、隐藏导入、排除模块和额外 PyInstaller 参数。
        - 使用临时 build/spec 目录，避免在源码目录留下中间文件。
        - 打包成功后会检查 EXE 是否真正生成。

    控制台模式:
        - ``"自动"``: 检测到 GUI 框架时隐藏黑框，否则保留控制台。
        - ``"隐藏"``: 强制使用 ``--noconsole``，适合 Tkinter、PyQt、PySide 等软件。
        - ``"显示"``: 强制使用 ``--console``，适合命令行脚本或需要 print 日志的工具。

    参数
        脚本路径: 要打包的 ``.py`` 脚本完整路径。
        输出目录: EXE 输出目录，默认为当前用户桌面。
        程序名称: EXE 文件名，不传时使用脚本文件名。
        图标路径: 程序图标路径，不传时不设置图标。
        控制台模式: ``"自动"``、``"隐藏"``、``"显示"`` 三选一。
        附加文件: 需要带入 EXE 的资源文件或目录，例如 ``{"配置.json": "."}``。
        隐藏导入: PyInstaller 没有自动识别的模块名。
        排除模块: 不需要打包进 EXE 的模块名，可用于减小体积。
        额外参数: 其它 PyInstaller 原生参数。
        清理缓存: 是否添加 ``--clean``。
        覆盖输出: 是否允许覆盖已存在的 EXE。
        显示命令: 是否打印最终的 PyInstaller 命令。

    返回值
        成功时返回生成的 EXE 路径；失败时返回 ``None``。
    """
    return _封装代码(
        脚本路径,
        单文件=True,
        输出目录=输出目录,
        程序名称=程序名称,
        图标路径=图标路径,
        控制台模式=控制台模式,
        附加文件=附加文件,
        隐藏导入=隐藏导入,
        排除模块=排除模块,
        额外参数=额外参数,
        清理缓存=清理缓存,
        覆盖输出=覆盖输出,
        显示命令=显示命令,
    )


if __name__ == "__main__":
    print("===== 示例1：打包 GUI 程序并自动隐藏黑框 =====")
    print(
        """封装代码_独立编译V3(
    脚本路径=r"D:\\Python源码\\你的界面程序.py",
    控制台模式="自动",
)"""
    )

    print("\n===== 示例2：强制隐藏 DOS 黑框 =====")
    print(
        """封装代码_独立编译V3(
    脚本路径=r"D:\\Python源码\\你的界面程序.py",
    控制台模式="隐藏",
    程序名称="我的软件",
    图标路径=r"D:\\Python源码\\图标.ico",
)"""
    )

    print("\n===== 示例3：带配置文件和隐藏导入一起打包 =====")
    print(
        """封装代码_独立编译V3(
    脚本路径=r"D:\\Python源码\\主程序.py",
    附加文件={r"D:\\Python源码\\配置.json": "."},
    隐藏导入=["requests", "pandas"],
    排除模块=["pytest"],
    控制台模式="隐藏",
)"""
    )
