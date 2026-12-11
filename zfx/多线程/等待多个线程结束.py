from collections.abc import Iterable
from math import isfinite
from threading import TIMEOUT_MAX, Thread, current_thread
from time import monotonic


def 等待多个线程结束(线程集合: Iterable[Thread], 超时秒数: float | None = None) -> bool:
    """等待一组已经启动的线程，用同一个超时预算判断是否全部结束。

    功能说明:
        等待一组已经启动的线程，用同一个超时预算判断是否全部结束。

    Args:
        线程集合 (Iterable[Thread]): 有限的线程列表、元组或其他可迭代对象。传入空集合也可以。
        超时秒数 (float | None): 默认 None，等到全部结束。0 仅检查状态。等待第二个及后续线程时，
            只能使用整组剩余的时间。若输入由生成器提供，生成器本身应能及时返回线程。

    Returns:
        bool: 全部结束时返回 True（包括空集合）；超时后仍有线程运行则返回 False。
        等待不会取消任务。线程执行中抛出的异常由线程报告。

    Raises:
        TypeError: 集合不能迭代、成员不是线程或秒数类型不合法时抛出 TypeError。
        ValueError: 秒数为负数、非有限数或超过平台上限时抛出 ValueError。
        RuntimeError: 集合包含当前线程或尚未启动的线程时抛出 RuntimeError。
    """
    if 超时秒数 is not None:
        if isinstance(超时秒数, bool) or not isinstance(超时秒数, (int, float)):
            raise TypeError("超时秒数应为整数、浮点数或 None")
        if 超时秒数 < 0 or 超时秒数 > TIMEOUT_MAX or not isfinite(超时秒数):
            raise ValueError("超时秒数应是平台允许范围内的非负有限数")
    截止时刻 = None if 超时秒数 is None else monotonic() + 超时秒数
    线程列表 = tuple(线程集合)
    for 线程 in 线程列表:
        if not isinstance(线程, Thread):
            raise TypeError("线程集合的成员应为 threading.Thread")
        if 线程 is current_thread() or 线程.ident is None:
            raise RuntimeError("不能等待当前线程或尚未启动的线程")
    for 线程 in 线程列表:
        剩余秒数 = None if 截止时刻 is None else min(超时秒数, max(0.0, 截止时刻 - monotonic()))
        线程.join(timeout=剩余秒数)
    return all(not 线程.is_alive() for 线程 in 线程列表)


if __name__ == "__main__":
    from threading import Event

    print("示例1：等到两个短任务都完成")
    已处理 = []
    作业 = [Thread(target=已处理.append, args=(名称,)) for 名称 in ("早班", "晚班")]
    for 线程 in 作业:
        线程.start()
    print(等待多个线程结束(作业, 2), sorted(已处理))

    print("示例2：空集合立即完成")
    print(等待多个线程结束([], 0))

    print("示例3：用生成器提供已完成的任务")
    print(等待多个线程结束((线程 for 线程 in 作业), 0))

    print("示例4：还有任务被阻塞时，零秒检查返回 False")
    放行 = Event()
    后台 = Thread(target=放行.wait, args=(2,))
    后台.start()
    try:
        print(等待多个线程结束([作业[0], 后台], 0))
    finally:
        放行.set()
        后台.join(timeout=3)

    print("示例5：集合中不能混入其他对象")
    try:
        等待多个线程结束([作业[0], "日报"], 2)
    except TypeError as 错误:
        print(错误)

    print("示例6：应用场景：等两份月报都生成后汇总")
    报表 = []
    导出任务 = [Thread(target=报表.append, args=(月份 + ".csv",)) for 月份 in ("六月", "七月")]
    for 线程 in 导出任务:
        线程.start()
    if 等待多个线程结束(导出任务, 超时秒数=2):
        print("可以交接", sorted(报表))
