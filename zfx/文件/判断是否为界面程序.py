from __future__ import annotations
import ast
import tokenize


def 判断是否为界面程序(脚本路径: str) -> bool:
    """根据源码导入内容，粗略判断 Python 脚本是否为 GUI 界面程序。

    功能说明:
        检查脚本中导入的图形界面库，为打包时是否显示控制台给出判断。
        - 用于辅助 PyInstaller 打包时自动决定是否隐藏 DOS 黑框。
        - 如果源码里导入了常见 GUI 框架，就返回 True。
        - 判断失败时返回 False，不影响正常打包。

    Args:
        脚本路径 (str): 要检测的 Python 脚本路径。

    Returns:
        bool: 像 GUI 程序时返回 ``True``；否则返回 ``False``。

    Notes:
        常见识别框架：
            - tkinter、PyQt5、PyQt6、PySide2、PySide6、wx、kivy、customtkinter、PySimpleGUI、dearpygui、flet、ttkbootstrap。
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


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        脚本 = 根目录 / "入口.py"
        print("示例1：普通脚本")
        脚本.write_text("print(1)", encoding="utf-8")
        print(判断是否为界面程序(脚本))

        print("示例2：直接导入界面库")
        脚本.write_text("import tkinter", encoding="utf-8")
        print(判断是否为界面程序(脚本))

        print("示例3：从库中导入控件")
        脚本.write_text("from tkinter import ttk", encoding="utf-8")
        print(判断是否为界面程序(脚本))

        print("示例4：语法错误")
        脚本.write_text("if", encoding="utf-8")
        print(判断是否为界面程序(脚本))

        print("示例5：脚本不存在")
        print(判断是否为界面程序(根目录 / "缺失.py"))

        print("示例6：应用场景：选择界面程序的控制台模式")
        脚本.write_text("import tkinter as tk", encoding="utf-8")
        print("隐藏控制台" if 判断是否为界面程序(脚本) else "保留控制台")
