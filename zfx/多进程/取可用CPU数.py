import os


def 取可用CPU数():
    """估算本进程可用的逻辑 CPU 数，供选择计算任务的并发数时参考。

    功能说明:
        估算本进程可用的逻辑 CPU 数，供选择计算任务的并发数时参考。

    Returns:
        int: 优先使用 Python 提供的进程 CPU 数。较旧版本会尝试读取 Linux 的 CPU 亲和性或 Windows 当前处理器组的进程亲和性掩码。无法获取时退回系统逻辑 CPU 数，最少返回 1。此数量不包含对 CPU 时间配额、内存和其他进程负载的估计。
    """
    try:
        数量 = os.process_cpu_count()
        if 数量 and 数量 > 0:
            return 数量
    except (AttributeError, OSError, NotImplementedError):
        pass

    try:
        允许的核心 = os.sched_getaffinity(0)
        if 允许的核心:
            return len(允许的核心)
    except (AttributeError, OSError, NotImplementedError):
        pass

    if os.name == "nt":
        import ctypes

        try:
            掩码类型 = ctypes.c_size_t
            进程掩码 = 掩码类型()
            系统掩码 = 掩码类型()
            读取掩码 = ctypes.WinDLL("kernel32", use_last_error=True).GetProcessAffinityMask
            读取掩码.argtypes = (ctypes.c_void_p, ctypes.POINTER(掩码类型), ctypes.POINTER(掩码类型))
            读取掩码.restype = ctypes.c_int
            # Windows 将伪句柄 -1 解释为调用进程，无需打开或关闭额外句柄。
            成功 = 读取掩码(ctypes.c_void_p(-1), ctypes.byref(进程掩码), ctypes.byref(系统掩码))
            if 成功 and 进程掩码.value:
                return 进程掩码.value.bit_count()
        except (AttributeError, OSError):
            pass

    try:
        return max(1, os.cpu_count() or 1)
    except (OSError, NotImplementedError):
        return 1


if __name__ == "__main__":
    from unittest.mock import patch

    print("示例1：查看本进程可用的逻辑核心数")
    print(取可用CPU数())

    print("示例2：任务较少时限制进程数")
    print("两份报表可用的工作数", min(2, 取可用CPU数()))

    print("示例3：单核环境留一个工作进程")
    with patch.object(os, "process_cpu_count", return_value=1, create=True):
        print(max(1, 取可用CPU数() - 1))

    print("示例4：按亲和性只使用指定的核心")
    with patch.object(os, "process_cpu_count", return_value=None, create=True), \
         patch.object(os, "sched_getaffinity", return_value={1, 3}, create=True):
        print(取可用CPU数())

    print("示例5：系统无法报告 CPU 数时提供最低值")
    with patch.object(os, "process_cpu_count", side_effect=OSError(), create=True), \
         patch.object(os, "sched_getaffinity", side_effect=OSError(), create=True), \
         patch.object(os, "name", "posix"), patch.object(os, "cpu_count", return_value=None):
        print(取可用CPU数())

    print("示例6：给手头的文件分配工作进程并预留一个核心")
    文件 = ["一月.csv", "二月.csv", "三月.csv"]
    预留后可用 = max(1, 取可用CPU数() - 1)
    print({"任务数": len(文件), "计划工作数": min(len(文件), 预留后可用)})
