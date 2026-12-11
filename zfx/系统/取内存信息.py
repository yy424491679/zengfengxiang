import os
import platform


def 取内存信息() -> dict:
    """获取当前系统的内存使用信息。

    功能说明:
        - 这个函数用于读取当前电脑的总内存、已用内存、可用内存和内存使用率。
        - 它会根据不同操作系统选择合适的读取方式，尽量在 Windows、Linux、macOS 上都返回统一格式的数据。
        - 如果获取失败，函数会返回空字典 ``{}``，方便你先判断再继续处理。

    Returns:
        dict: 成功时返回包含内存信息的字典；失败时返回空字典 ``{}``。
    """
    try:
        系统名称 = platform.system().lower()

        if 系统名称 == "windows":
            import ctypes

            class MEMORYSTATUSEX(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong),
                    ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong),
                    ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong),
                    ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong),
                    ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]

            状态 = MEMORYSTATUSEX()
            状态.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
            if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(状态)):
                return {}

            总内存 = 状态.ullTotalPhys / (1024 ** 2)
            可用内存 = 状态.ullAvailPhys / (1024 ** 2)
            已用内存 = 总内存 - 可用内存
            使用率 = round((已用内存 / 总内存) * 100, 2) if 总内存 else 0.0

            return {
                "总内存_MB": round(总内存, 2),
                "已用内存_MB": round(已用内存, 2),
                "可用内存_MB": round(可用内存, 2),
                "使用率_%": 使用率,
            }

        if 系统名称 in ("linux", "darwin"):
            if os.path.exists("/proc/meminfo"):
                with open("/proc/meminfo", "r", encoding="utf-8") as 文件:
                    内容 = 文件.read()

                数据 = {}
                for 行 in 内容.splitlines():
                    if ":" not in 行:
                        continue
                    键, 值 = 行.split(":", 1)
                    数字部分 = 值.strip().split()[0]
                    数据[键.strip()] = int(数字部分)

                总内存 = 数据.get("MemTotal", 0) / 1024
                可用内存 = 数据.get("MemAvailable", 数据.get("MemFree", 0)) / 1024
            else:
                页大小 = os.sysconf("SC_PAGE_SIZE")
                总页数 = os.sysconf("SC_PHYS_PAGES")
                可用页数 = os.sysconf("SC_AVPHYS_PAGES")
                总内存 = (页大小 * 总页数) / (1024 ** 2)
                可用内存 = (页大小 * 可用页数) / (1024 ** 2)

            已用内存 = 总内存 - 可用内存
            使用率 = round((已用内存 / 总内存) * 100, 2) if 总内存 else 0.0

            return {
                "总内存_MB": round(总内存, 2),
                "已用内存_MB": round(已用内存, 2),
                "可用内存_MB": round(可用内存, 2),
                "使用率_%": 使用率,
            }

        return {}
    except Exception:
        return {}


if __name__ == "__main__":
    from unittest.mock import mock_open, patch

    # 用虚构的 Linux 内存信息演示几种状态，不访问本机系统文件。
    with patch.object(platform, "system", return_value="Linux"), patch.object(os.path, "exists", return_value=True), patch("builtins.open", mock_open()) as 读取:
        print("示例1：查看总量和可用量")
        读取.return_value.read.return_value = "MemTotal: 8192 kB\nMemAvailable: 4096 kB"
        print(取内存信息())

        print("示例2：只有旧版空闲字段")
        读取.return_value.read.return_value = "MemTotal: 8192 kB\nMemFree: 2048 kB"
        print(取内存信息())

        print("示例3：总量为零")
        读取.return_value.read.return_value = "MemTotal: 0 kB"
        print(取内存信息())

        print("示例4：系统记录格式错误")
        读取.return_value.read.return_value = "MemTotal: unknown"
        print(取内存信息())

        print("示例5：文件访问被拒绝")
        读取.side_effect = PermissionError()
        print(取内存信息())

        print("示例6：应用场景：给报告加入高负载提示")
        读取.side_effect = None
        读取.return_value.read.return_value = "MemTotal: 8192 kB\nMemAvailable: 512 kB"
        占用 = 取内存信息().get("使用率_%", 0)
        print("占用较高" if 占用 > 80 else "占用正常", 占用)
