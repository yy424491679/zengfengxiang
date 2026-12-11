import math
import time
from multiprocessing.process import BaseProcess


def 等待多个进程结束(进程集合, 超时秒数=None):
    """等到一批已经启动的子进程全部退出。

    功能说明:
        整批作业共享一个等待时限。

    Args:
        进程集合 (Iterable[multiprocessing.Process]): 由当前进程启动的一组 Process 对象，可传列表或其他可迭代对象。
        超时秒数 (float | None): 默认 None，一直等待。0 立即检查，正数是整个批次最多等待的秒数。

    Returns:
        bool: 全部已经结束（含非零退出）或集合为空时返回 True。到期还有进程运行时返回 False，子进程会继续执行。遇到尚未启动的子进程时抛出 ValueError。已关闭的进程对象或非法超时也会抛出异常。

    Notes:
        截止时间用单调时钟计算，调整系统日期不影响等待。传入的迭代器本身应能及时返回。
    """
    if 超时秒数 is not None:
        if isinstance(超时秒数, bool) or not isinstance(超时秒数, (int, float)):
            raise TypeError("超时秒数应为非负秒数或 None")
        if 超时秒数 < 0 or not math.isfinite(超时秒数):
            raise ValueError("超时秒数必须是有限的非负数")
    截止时刻 = None if 超时秒数 is None else time.monotonic() + 超时秒数
    for 进程 in 进程集合:
        if isinstance(进程, BaseProcess) and 进程.pid is None:
            raise ValueError("子进程尚未启动，请先调用 start() 再等待结束")
        剩余秒数 = None if 截止时刻 is None else max(0.0, 截止时刻 - time.monotonic())
        进程.join(剩余秒数)
        if 进程.exitcode is None:
            return False
    return True


if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    上下文 = multiprocessing.get_context("spawn")

    print("示例1：等待单项批次")
    日报 = 上下文.Process(target=int)
    日报.start()
    print(等待多个进程结束([日报]))

    print("示例2：空批次已完成")
    print(等待多个进程结束([], 超时秒数=0))

    print("示例3：已经结束的作业可立即检查")
    print(等待多个进程结束((作业 for 作业 in [日报]), 0))

    print("示例4：仍在运行的作业会超时")
    许可 = 上下文.Event()
    作业 = 上下文.Process(target=许可.wait, args=(5,))
    作业.start()
    try:
        print(等待多个进程结束([作业], 0.01))
    finally:
        许可.set()
        作业.join()

    print("示例5：拒绝负数超时")
    try:
        等待多个进程结束([], -1)
    except ValueError as 错误:
        print(错误)

    print("示例6：两份报表都结束后再汇总退出代码")
    作业列表 = [上下文.Process(name=名称, target=int) for 名称 in ("早班报表", "晚班报表")]
    for 作业 in 作业列表:
        作业.start()
    if 等待多个进程结束(作业列表, 10):
        print({作业.name: 作业.exitcode for 作业 in 作业列表})
    else:
        print("到达汇总时限，等待剩余作业退出")
        等待多个进程结束(作业列表)
