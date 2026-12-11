import psutil


def PID_取线程数(pid: int | str) -> int:
    """
    根据进程 PID 获取当前线程数量。

    功能说明：
        - 线程数量包含主线程和该进程当前持有的全部线程。
        - 当 PID 不存在、无权限访问、参数无效或发生异常时，返回 0。

    参数
        pid (int | str): 要查询的进程 PID。

    返回值
        int: 成功返回线程数量；失败返回 0。
    """
    try:
        pid = int(pid)
        return psutil.Process(pid).num_threads()
    except Exception:
        return 0
