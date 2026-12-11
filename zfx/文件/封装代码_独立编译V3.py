from __future__ import annotations

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.文件"

# 保留旧版脚本可以从本模块导入的辅助名称。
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
from .判断是否为界面程序 import 判断是否为界面程序
from ._整理字符串列表 import _整理字符串列表
from ._生成附加文件参数 import _生成附加文件参数
from ._获取PyInstaller命令 import _获取PyInstaller命令
from ._封装代码 import _封装代码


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

    Args:
        脚本路径 (str): 要打包的 ``.py`` 脚本完整路径。
        输出目录 (str | None): EXE 输出目录，默认为当前用户桌面。
        程序名称 (str | None): EXE 文件名，不传时使用脚本文件名。
        图标路径 (str | None): 程序图标路径，不传时不设置图标。
        控制台模式 (str): ``"自动"``、``"隐藏"``、``"显示"`` 三选一。
        附加文件 (dict[str, str] | Iterable[tuple[str, str]] | None): 需要带入 EXE 的资源文件或目录，例如 ``{"配置.json": "."}``。
        隐藏导入 (str | Iterable[str] | None): PyInstaller 没有自动识别的模块名。
        排除模块 (str | Iterable[str] | None): 不需要打包进 EXE 的模块名，可用于减小体积。
        额外参数 (str | Iterable[str] | None): 其它 PyInstaller 原生参数。
        清理缓存 (bool): 是否添加 ``--clean``。
        覆盖输出 (bool): 是否允许覆盖已存在的 EXE。
        显示命令 (bool): 是否打印最终的 PyInstaller 命令。

    Returns:
        str | None: 成功时返回生成的 EXE 路径；失败时返回 ``None``。

    Notes:
        控制台模式：
            - ``"自动"``: 检测到 GUI 框架时隐藏黑框，否则保留控制台。
            - ``"隐藏"``: 强制使用 ``--noconsole``，适合 Tkinter、PyQt、PySide 等软件。
            - ``"显示"``: 强制使用 ``--console``，适合命令行脚本或需要 print 日志的工具。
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
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        import os
        import subprocess
        from unittest.mock import patch

        脚本 = 根目录 / "报表.py"
        脚本.write_text("print(42)", encoding="utf-8")
        输出 = 根目录 / "dist"
        输出.mkdir()
        # 用样本产物代替真正的构建，让示例可以核对程序路径。
        产物目录 = 输出
        产物目录.mkdir(exist_ok=True)
        产物 = 产物目录 / ("报表.exe" if os.name == "nt" else "报表")
        产物.touch()
        with patch.object(subprocess, "run") as 打包:
            print("示例1：普通打包请求")
            print(封装代码_独立编译V3(脚本, 输出目录=str(根目录 / "dist"), 显示命令=False))

            print("示例2：默认入口和额外导入")
            print(封装代码_独立编译V3(脚本, 输出目录=str(根目录 / "dist"), 显示命令=False, 隐藏导入=["csv"]))

            print("示例3：保留已有输出")
            print(封装代码_独立编译V3(脚本, 输出目录=str(根目录 / "dist"), 显示命令=False, 覆盖输出=False))

            print("示例4：入口不存在")
            print(封装代码_独立编译V3(根目录 / "缺失.py", 输出目录=str(根目录 / "dist"), 显示命令=False))

            print("示例5：工具执行失败")
            打包.side_effect = subprocess.CalledProcessError(2, "模拟打包")
            print(封装代码_独立编译V3(脚本, 输出目录=str(根目录 / "dist"), 显示命令=False))

            print("示例6：应用场景：为报表程序一并收集资源")
            打包.side_effect = None
            模板 = 根目录 / "模板.txt"
            模板.write_text("金额", encoding="utf-8")
            结果 = 封装代码_独立编译V3(脚本, 输出目录=str(根目录 / "dist"), 显示命令=False, 附加文件={str(模板): "assets"})
            print("构建记录", 结果)
