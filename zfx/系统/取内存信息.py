import os
import platform


def 取内存信息() -> dict:
    """获取当前系统的内存使用信息。

    功能说明:
        - 这个函数用于读取当前电脑的总内存、已用内存、可用内存和内存使用率。
        - 它会根据不同操作系统选择合适的读取方式，尽量在 Windows、Linux、macOS 上都返回统一格式的数据。
        - 如果获取失败，函数会返回空字典 ``{}``，方便你先判断再继续处理。

    返回值
        成功时返回包含内存信息的字典；失败时返回空字典 ``{}``。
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
    print("===== 示例1：基础用法-直接获取内存信息 =====")
    print("结果:", 取内存信息())

    print("\n===== 示例2：基础用法-单独查看总内存 =====")
    信息 = 取内存信息()
    print("结果:", 信息.get("总内存_MB") if 信息 else None)

    print("\n===== 示例3：边界情况-获取失败时先判断空字典 =====")
    信息 = 取内存信息()
    print("是否为空字典:", 信息 == {})

    print("\n===== 示例4：边界情况-查看内存使用率字段 =====")
    信息 = 取内存信息()
    print("结果:", 信息.get("使用率_%") if 信息 else None)

    print("\n===== 示例5：异常情况-函数内部已做兜底处理 =====")
    print("结果:", 取内存信息())

    print("\n===== 示例6：应用场景-生成一条系统监控摘要 =====")
    信息 = 取内存信息()
    摘要 = {
        "机器名": "办公主机A01",
        "总内存_MB": 信息.get("总内存_MB") if 信息 else None,
        "内存使用率_%": 信息.get("使用率_%") if 信息 else None,
    }
    print("结果:", 摘要)
