
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.目录"

# 保留旧版脚本可以从本模块导入的辅助名称。
import ctypes
import os
from pathlib import Path
from uuid import UUID
from ._Windows桌面 import _Windows桌面


def 取系统桌面目录() -> str | None:
    """读取当前用户的桌面位置。

    功能说明:
        Windows 优先使用系统登记的路径，以支持 OneDrive 和其他重定向目录。

        Windows 优先使用系统登记的桌面位置，支持重定向到其他盘或 OneDrive。
        系统查询失败或登记的目录不存在时，回退到 USERPROFILE 下的 Desktop。
        其他系统沿用当前用户主目录下的 Desktop。目录不存在或无法访问时返回 None。

    Returns:
        str | None: 当前用户可访问的桌面目录；无法确定时返回 None。
    """
    try:
        if os.name == "nt":
            桌面 = _Windows桌面()
            if 桌面 is not None and 桌面.is_dir():
                return str(桌面)
            用户目录 = os.environ.get("USERPROFILE")
            if not 用户目录:
                return None
            桌面 = Path(用户目录) / "Desktop"
        else:
            桌面 = Path.home() / "Desktop"
        return str(桌面) if 桌面.is_dir() else None
    except Exception:
        return None


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        from types import SimpleNamespace
        from unittest.mock import patch

        旧桌面 = 根目录 / "Desktop"
        旧桌面.mkdir()
        新桌面 = 根目录 / "工作桌面"
        新桌面.mkdir()
        系统 = SimpleNamespace(name="nt", environ={"USERPROFILE": str(根目录)})
        with patch("__main__.os", 系统), patch("__main__._Windows桌面", return_value=新桌面) as 查询:
            print("示例1：已登记桌面路径")
            print(取系统桌面目录())

            print("示例2：默认路径也可被登记")
            查询.return_value = 旧桌面
            print(取系统桌面目录())

            print("示例3：登记的路径失效")
            查询.return_value = 根目录 / "无效"
            print(取系统桌面目录())

            print("示例4：查询失败回退")
            查询.return_value = None
            print(取系统桌面目录())

            print("示例5：用户目录缺失")
            系统.environ.clear()
            print(取系统桌面目录())

            print("示例6：应用场景：为报表选择可用输出位置")
            查询.return_value = 新桌面
            桌面 = 取系统桌面目录()
            if 桌面:
                print(Path(桌面) / "日报.csv")
