from __future__ import annotations

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.文件"

import os
import shlex
import subprocess
import tempfile
from pathlib import Path
from typing import Iterable
from .判断是否为界面程序 import 判断是否为界面程序
from ._整理字符串列表 import _整理字符串列表
from ._生成附加文件参数 import _生成附加文件参数
from ._获取PyInstaller命令 import _获取PyInstaller命令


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
    """按照选定的打包方式生成桌面程序。

    功能说明:
        调用 PyInstaller，把指定脚本和资源打包成单文件程序或可分发的程序目录。

    Args:
        脚本路径 (str): 要打包的 ``.py`` 脚本完整路径。
        单文件 (bool): 选择打包成一个可执行文件还是包含依赖的目录。
        输出目录 (str | None): 输出根目录，默认为当前用户桌面。
        程序名称 (str | None): 程序名称，不传时使用脚本文件名。
        图标路径 (str | None): 程序图标路径。
        控制台模式 (str): ``"自动"``、``"隐藏"``、``"显示"`` 三选一。
        附加文件 (dict[str, str] | Iterable[tuple[str, str]] | None): 源路径与打包内目标目录的映射。
        隐藏导入 (str | Iterable[str] | None): PyInstaller 没有自动识别的模块名。
        排除模块 (str | Iterable[str] | None): 不需要打包的模块名。
        额外参数 (str | Iterable[str] | None): 其它 PyInstaller 原生参数。
        清理缓存 (bool): 是否添加 ``--clean``。
        覆盖输出 (bool): 是否允许替换已存在的输出目录。
        显示命令 (bool): 是否打印最终的 PyInstaller 命令。

    Returns:
        str | None: 成功返回可执行文件路径，校验失败或打包失败时返回 None。
    """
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
            print(_封装代码(脚本, 单文件=True, 输出目录=str(根目录 / "dist"), 显示命令=False))

            print("示例2：默认入口和额外导入")
            print(_封装代码(脚本, 单文件=True, 输出目录=str(根目录 / "dist"), 显示命令=False, 隐藏导入=["csv"]))

            print("示例3：保留已有输出")
            print(_封装代码(脚本, 单文件=True, 输出目录=str(根目录 / "dist"), 显示命令=False, 覆盖输出=False))

            print("示例4：入口不存在")
            print(_封装代码(根目录 / "缺失.py", 单文件=True, 输出目录=str(根目录 / "dist"), 显示命令=False))

            print("示例5：工具执行失败")
            打包.side_effect = subprocess.CalledProcessError(2, "模拟打包")
            print(_封装代码(脚本, 单文件=True, 输出目录=str(根目录 / "dist"), 显示命令=False))

            print("示例6：应用场景：为报表程序一并收集资源")
            打包.side_effect = None
            模板 = 根目录 / "模板.txt"
            模板.write_text("金额", encoding="utf-8")
            结果 = _封装代码(脚本, 单文件=True, 输出目录=str(根目录 / "dist"), 显示命令=False, 附加文件={str(模板): "assets"})
            print("构建记录", 结果)
