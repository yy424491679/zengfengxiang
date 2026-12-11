from __future__ import annotations

from pathlib import Path
from typing import Any, Union


路径类型 = Union[str, Path]


def 设置图标(子窗口对象: Any, 图标路径: 路径类型) -> bool:
    """设置子窗口左上角和任务栏显示的图标。

    功能说明:
        设置子窗口左上角和任务栏显示的图标，常用于给设置窗口、工具窗口配置 ico 图标。

    Args:
        子窗口对象 (tk.Toplevel): 由 子窗口.创建() 创建出来的子窗口对象。
        图标路径 (str | Path): 图标文件路径，Windows 下通常使用 .ico 文件。

    Returns:
        bool: 设置成功返回 True，文件不存在或设置失败返回 False。
    """
    try:
        路径 = Path(图标路径)
        if not 路径.exists() or not 路径.is_file():
            return False
        子窗口对象.iconbitmap(str(路径))
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 子窗口 as 子窗口模块, 父窗口 as 父窗口模块

    # ===== 示例1：设置 ico 图标 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.设置图标(窗口, r"C:\图标\app.ico"))
    父窗口.destroy()

    # ===== 示例2：相对路径图标 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.设置图标(窗口, "app.ico"))
    父窗口.destroy()

    # ===== 示例3：不存在的图标返回 False =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.设置图标(窗口, r"C:\不存在\app.ico"))
    父窗口.destroy()

    # ===== 示例4：空路径返回 False =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.设置图标(窗口, ""))
    父窗口.destroy()

    # ===== 示例5：异常情况，子窗口对象无效返回 False =====
    print("结果:", 子窗口模块.设置图标(None, r"C:\图标\app.ico"))

    # ===== 示例6：应用场景-创建关于窗口后设置图标 =====
    父窗口 = 父窗口模块.创建("主窗口", "500x350")
    关于窗口 = 子窗口模块.创建(父窗口, "关于")
    图标路径 = r"C:\图标\about.ico"
    print("图标设置结果:", 子窗口模块.设置图标(关于窗口, 图标路径))
    父窗口.destroy()
