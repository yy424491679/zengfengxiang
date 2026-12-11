import ctypes
from pathlib import Path
from uuid import UUID


def _Windows桌面():
    """读取 Windows 登记的桌面位置。

    功能说明:
        查询 Windows 为当前用户登记的桌面目录，包括手动移到其他磁盘的桌面。

    Returns:
        Path | None: 查询成功返回桌面路径，无法查询时返回 None。
    """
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


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        from unittest.mock import Mock, patch

        # 预置路径缓冲区，模拟系统把一个目录地址填入查询结果。
        有路径 = ctypes.c_wchar_p(str(根目录))
        无路径 = ctypes.c_wchar_p()
        with patch.object(ctypes, "windll", Mock(), create=True) as 接口, patch.object(ctypes, "c_wchar_p", return_value=有路径) as 缓冲:
            查询 = 接口.shell32.SHGetKnownFolderPath
            print("示例1：接口成功并返回路径")
            查询.return_value = 0
            print(_Windows桌面())

            print("示例2：路径使用后释放")
            _Windows桌面()
            print(接口.ole32.CoTaskMemFree.called)

            print("示例3：接口返回空地址")
            缓冲.return_value = 无路径
            print(_Windows桌面())

            print("示例4：系统拒绝查询")
            查询.return_value = -1
            print(_Windows桌面())

            print("示例5：系统接口抛出异常")
            查询.side_effect = OSError("模拟失败")
            print(_Windows桌面())

            print("示例6：应用场景：确定报表目录的回退位置")
            目标 = _Windows桌面() or 根目录
            print(目标 / "报表.csv")
