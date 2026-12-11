from math import isfinite
from threading import TIMEOUT_MAX, Thread


def 等待线程结束(线程对象: Thread, 超时秒数: float | None = None) -> bool:
    """等待已启动的线程结束。

    功能说明:
        可以限定等待时间，并通过返回值判断线程是否还在执行。

    Args:
        线程对象 (Thread): 标准库 Thread 对象，也可以是“启动线程”返回的对象。
        超时秒数 (float | None): 默认 None，等到线程结束。0 表示只检查当前状态，也可以使用非负小数。

    Returns:
        bool: 已结束返回 True，等待到时仍在执行返回 False。等待超时不会停止线程。
        True 只表示线程已结束，目标函数是否执行成功需要由任务结果或错误记录判断。

    Raises:
        TypeError: 线程对象或秒数类型错误时抛出 TypeError。
        ValueError: 负数、非有限秒数或超过平台上限会抛出 ValueError。
        RuntimeError: 等待尚未启动的线程或等待当前线程本身会抛出 RuntimeError。
    """
    if not isinstance(线程对象, Thread):
        raise TypeError("线程对象应为 threading.Thread")
    if 超时秒数 is not None:
        if isinstance(超时秒数, bool) or not isinstance(超时秒数, (int, float)):
            raise TypeError("超时秒数应为整数、浮点数或 None")
        if 超时秒数 < 0 or 超时秒数 > TIMEOUT_MAX or not isfinite(超时秒数):
            raise ValueError("超时秒数应是平台允许范围内的非负有限数")
    线程对象.join(timeout=超时秒数)
    return not 线程对象.is_alive()


if __name__ == "__main__":
    from threading import Event, current_thread

    print("示例1：等到任务结束")
    完成 = Thread(target=lambda: None)
    完成.start()
    print(等待线程结束(完成, 2))

    print("示例2：已结束的线程可直接检查")
    print(等待线程结束(完成, 0))

    print("示例3：超时后线程仍可继续")
    放行 = Event()
    作业 = Thread(target=放行.wait, args=(2,))
    作业.start()
    try:
        print("已结束", 等待线程结束(作业, 0))
    finally:
        放行.set()
        作业.join(timeout=3)

    print("示例4：不能等待自身")
    try:
        等待线程结束(current_thread(), 0)
    except RuntimeError as 错误:
        print(错误)

    print("示例5：未启动的线程不能等待")
    try:
        等待线程结束(Thread(), 0)
    except RuntimeError as 错误:
        print(错误)

    print("示例6：应用场景：确认日报已经生成再读取结果")
    日报 = []
    生成 = Thread(target=日报.append, args=("收款 30 元",))
    生成.start()
    if 等待线程结束(生成, 超时秒数=2):
        print("交接内容", 日报)
