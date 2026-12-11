from __future__ import annotations

from pathlib import Path
from typing import Any, Union


路径类型 = Union[str, Path]


def 设置图标(窗口对象: Any, 图标路径: 路径类型) -> bool:
    """设置父窗口标题栏和任务栏图标。

    功能说明:
        这个函数用于给父窗口设置图标。
        在 Windows 上最常用的是 .ico 图标文件。
        图标路径不存在或格式不支持时返回 False。
        设置成功返回 True，设置失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。
        图标路径 (str | Path): 图标文件路径，通常是 .ico 文件。

    Returns:
        bool: 设置成功返回 True。失败时返回 False。
    """
    try:
        路径 = Path(图标路径)
        if not 路径.exists() or not 路径.is_file():
            return False
        窗口对象.iconbitmap(str(路径))
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from pathlib import Path

    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：设置 ico 图标 =====")
    窗口 = 父窗口模块.创建("图标窗口", "400x300")
    print("结果:", 父窗口模块.设置图标(窗口, r"C:\Users\Administrator\Desktop\app.ico"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：使用 Path 对象传入图标路径 =====")
    窗口 = 父窗口模块.创建("图标窗口", "400x300")
    图标 = Path(r"C:\Users\Administrator\Desktop\app.ico")
    print("结果:", 父窗口模块.设置图标(窗口, 图标))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：边界情况，图标路径不存在会返回 False =====")
    窗口 = 父窗口模块.创建("图标窗口", "400x300")
    print("结果:", 父窗口模块.设置图标(窗口, r"C:\不存在\app.ico"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，传入目录会返回 False =====")
    窗口 = 父窗口模块.创建("图标窗口", "400x300")
    print("结果:", 父窗口模块.设置图标(窗口, r"C:\Users\Administrator\Desktop"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.设置图标(None, r"C:\Users\Administrator\Desktop\app.ico"))

    print("\n===== 示例6：应用场景-程序启动时尝试设置图标 =====")
    窗口 = 父窗口模块.创建("我的工具", "420x260")
    图标路径 = Path(r"C:\Users\Administrator\Desktop\app.ico")
    if not 父窗口模块.设置图标(窗口, 图标路径):
        print("图标设置失败，继续使用默认图标")
    if 窗口:
        窗口.destroy()
