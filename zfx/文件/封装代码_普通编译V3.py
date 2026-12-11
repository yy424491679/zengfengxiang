from __future__ import annotations

from typing import Iterable

if __package__:
    from .封装代码_独立编译V3 import _封装代码
else:
    # 兼容直接运行这个文件查看示例。
    from 封装代码_独立编译V3 import _封装代码


def 封装代码_普通编译V3(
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
    """使用 PyInstaller 把 Python 脚本打包成普通目录结构。

    功能说明:
        - 使用 ``--onedir`` 模式，EXE 和依赖文件保存在同一目录中。
        - 默认输出到桌面，也可自定义输出目录和程序名称。
        - 支持图标、附加文件、隐藏导入、排除模块和 PyInstaller 额外参数。
        - 可自动识别 GUI 程序，也可强制显示或隐藏控制台。
        - 打包中间文件使用临时目录，不污染源码目录。

    参数
        脚本路径: 要打包的 ``.py`` 脚本完整路径。
        输出目录: 输出根目录，默认为当前用户桌面。
        程序名称: 程序名称，不传时使用脚本文件名。
        图标路径: 程序图标路径。
        控制台模式: ``"自动"``、``"隐藏"``、``"显示"`` 三选一。
        附加文件: 源路径与打包内目标目录的映射。
        隐藏导入: PyInstaller 没有自动识别的模块名。
        排除模块: 不需要打包的模块名。
        额外参数: 其它 PyInstaller 原生参数。
        清理缓存: 是否添加 ``--clean``。
        覆盖输出: 是否允许替换已存在的输出目录。
        显示命令: 是否打印最终的 PyInstaller 命令。

    返回值
        成功时返回输出目录中的 EXE 路径；失败时返回 ``None``。
    """
    return _封装代码(
        脚本路径,
        单文件=False,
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
    print("===== 示例1：普通命令行程序 =====")
    print(
        '''封装代码_普通编译V3(
    脚本路径=r"D:\\Python源码\\主程序.py",
    控制台模式="显示",
)'''
    )

    print("\n===== 示例2：GUI程序、图标和自定义名称 =====")
    print(
        '''封装代码_普通编译V3(
    脚本路径=r"D:\\Python源码\\界面程序.py",
    程序名称="我的软件",
    图标路径=r"D:\\Python源码\\图标.ico",
    控制台模式="自动",
)'''
    )

    print("\n===== 示例3：携带资源和隐藏导入 =====")
    print(
        '''封装代码_普通编译V3(
    脚本路径=r"D:\\Python源码\\主程序.py",
    附加文件={r"D:\\Python源码\\配置.json": "."},
    隐藏导入=["requests", "pandas"],
    排除模块=["pytest"],
)'''
    )
