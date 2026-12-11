import ctypes
import os
from pathlib import Path
from uuid import UUID


def _Windows桌面():
    """从系统读取当前用户的桌面位置，包括经重定向的目录。"""
    桌面标识 = UUID("B4BFCC3A-DB2C-424C-B029-7FE99A87C641").bytes_le
    标识缓冲 = (ctypes.c_ubyte * 16).from_buffer_copy(桌面标识)
    路径 = ctypes.c_wchar_p()
    try:
        状态 = ctypes.windll.shell32.SHGetKnownFolderPath(ctypes.byref(标识缓冲), 0, None, ctypes.byref(路径))
        if 状态 == 0 and 路径.value:
            return Path(路径.value)
        return None
    except (AttributeError, OSError):
        return None
    finally:
        if 路径:
            ctypes.windll.ole32.CoTaskMemFree(ctypes.cast(路径, ctypes.c_void_p))


def 取系统桌面目录() -> str | None:
    """返回当前用户桌面目录的绝对路径。

    Windows 优先使用系统登记的桌面位置，支持重定向到其他盘或 OneDrive。
    系统查询失败或登记的目录不存在时，回退到 USERPROFILE 下的 Desktop。
    其他系统沿用当前用户主目录下的 Desktop。目录不存在或无法访问时返回 None。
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
