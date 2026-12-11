import math
import multiprocessing
from multiprocessing.process import BaseProcess


def 终止进程(进程对象, 超时秒数=None):
    """对自己创建且仍在运行的子进程发送强制终止命令，然后等待它退出。

    功能说明:
        已经自然结束的
        子进程只等待回收，原退出代码保留。此操作只处理传入的进程。

    Args:
        进程对象 (multiprocessing.Process): 已经启动的 multiprocessing 子进程对象。
        超时秒数 (float | None): 默认 None，等待确认退出。0 表示发送命令后立即检查，正数限定等待时间。

    Returns:
        bool: 子进程已退出返回 True。到期还没有退出返回 False，此时可以稍后再次等待。无效参数、未启动的进程、关闭的进程句柄或强制终止失败会抛出异常。

    Notes:
        强制终止可能打断写文件、锁或队列操作，子进程的 finally 不保证执行。
        普通停止流程应先发出停止事件，确认业务任务不再需要后再考虑强制终止。
    """
    if 超时秒数 is not None:
        if isinstance(超时秒数, bool) or not isinstance(超时秒数, (int, float)):
            raise TypeError("超时秒数应为非负秒数或 None")
        if 超时秒数 < 0 or not math.isfinite(超时秒数):
            raise ValueError("超时秒数必须是有限的非负数")
    if not isinstance(进程对象, BaseProcess):
        raise TypeError("需要已启动的子进程对象")
    if 进程对象 is multiprocessing.current_process() or 进程对象.pid is None:
        raise ValueError("只能终止当前调用者已经启动的子进程")
    if 进程对象.is_alive():
        进程对象.terminate()
    进程对象.join(超时秒数)
    return 进程对象.exitcode is not None


if __name__ == "__main__":
    import sys
    import time
    multiprocessing.freeze_support()
    上下文 = multiprocessing.get_context("spawn")

    print("示例1：终止专用于演示的休眠进程")
    作业 = 上下文.Process(target=time.sleep, args=(10,))
    作业.start()
    print(终止进程(作业, 5))

    print("示例2：对已结束的进程重复检查")
    print(终止进程(作业, 0), 作业.exitcode)

    print("示例3：保留自然结束时的退出代码")
    作业 = 上下文.Process(target=sys.exit, args=(7,))
    作业.start()
    作业.join()
    print(终止进程(作业), 作业.exitcode)

    print("示例4：拒绝尚未启动的对象")
    try:
        终止进程(上下文.Process())
    except ValueError as 错误:
        print(错误)

    print("示例5：不接受当前进程作为终止目标")
    try:
        终止进程(multiprocessing.current_process(), 0)
    except ValueError as 错误:
        print(错误)

    print("示例6：给单独创建的超时演示作业留出结束机会")
    作业 = 上下文.Process(target=time.sleep, args=(10,), name="演示中的超时任务")
    作业.start()
    作业.join(0.05)
    if 作业.is_alive():
        结束 = 终止进程(作业, 超时秒数=2)
        print(作业.name, "已停止" if 结束 else "仍在退出")
        if not 结束:
            作业.join()
