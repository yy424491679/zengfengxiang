import psutil


def PID_是否正在运行(pid: int | str) -> bool:
    """
    判断指定 PID 对应的进程当前是否正在运行。

    功能说明：
        - 进程存在且 is_running() 为 True 时返回 True。
        - 参数无效、进程不存在或发生异常时返回 False。

    参数
        pid (int | str): 要判断的进程 PID。

    返回值
        bool: 进程正在运行返回 True；否则返回 False。
    """
    try:
        pid = int(pid)
        return psutil.Process(pid).is_running()
    except Exception:
        return False
