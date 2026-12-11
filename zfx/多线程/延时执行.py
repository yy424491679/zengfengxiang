import math
from collections.abc import Callable
from threading import TIMEOUT_MAX, Timer
from typing import Any


def 延时执行(延时秒数: int | float, 目标函数: Callable[..., Any], /, *参数, **关键字参数) -> Timer:
    """在等待指定秒数后，由单独的线程执行一次目标函数，调用方可以继续处理其他工作。

    功能说明:
        在等待指定秒数后，由单独的线程执行一次目标函数，调用方可以继续处理其他工作。

    Args:
        延时秒数 (int | float): 以秒为单位的非负整数或有限浮点数，可填写 0.5 等小数。
            传入 0 时也会开一个线程，回调可能在本函数返回前就已执行。
        目标函数 (Callable[..., Any]): 要调用的函数。前两项参数都按位置传入，此后的位置参数和关键字参数原样交给它。
        *参数 (Any): 传给目标函数的位置参数，保持调用时的顺序。
        **关键字参数 (Any): 按名称传给目标函数的参数。

    Returns:
        Timer: 返回已经启动的 threading.Timer。等待期间可以调用 cancel() 撤销，再用 join() 等线程结束。
        如果回调已经开始，cancel() 无法中止它；需要确认回调是否执行时，可由回调记录结果。
        定时器是守护线程。程序只剩守护线程时可以退出，未完成的回调可能来不及执行。
        需要交付结果时，请在退出前等待定时器完成；join() 返回 None。

    Raises:
        TypeError: 秒数不是整数或浮点数、或目标不可调用时抛出 TypeError。
        ValueError: 负数、无穷大、非数值浮点数或超过当前平台计时上限的秒数会抛出 ValueError。
    """
    if isinstance(延时秒数, bool) or not isinstance(延时秒数, (int, float)):
        raise TypeError("延时秒数应为整数或浮点数")
    if 延时秒数 < 0 or 延时秒数 > TIMEOUT_MAX or not math.isfinite(延时秒数):
        raise ValueError("延时秒数应是非负有限数，并且不能超过当前平台的计时上限")
    if not callable(目标函数):
        raise TypeError("目标函数必须可调用")

    定时器 = Timer(延时秒数, 目标函数, args=参数, kwargs=关键字参数)
    定时器.daemon = True
    定时器.start()
    return 定时器


if __name__ == "__main__":
    from threading import Event, current_thread

    print("示例1：稍后登记一条提醒")
    提醒 = []
    定时器 = 延时执行(0.01, 提醒.append, "班次交接")
    定时器.join(timeout=2)
    print(提醒)

    print("示例2：同时传递位置参数和关键字参数")
    处理记录 = []

    def 登记(订单, *, 状态):
        处理记录.append((订单, 状态))

    定时器 = 延时执行(0.01, 登记, "A12", 状态="就绪")
    定时器.join(timeout=2)
    print(处理记录)

    print("示例3：在尚未触发时取消")
    已提醒 = Event()
    定时器 = 延时执行(3600, 已提醒.set)
    定时器.cancel()
    定时器.join(timeout=2)
    print("回调已执行", 已提醒.is_set())

    print("示例4：零秒延时也由独立线程执行")
    线程名 = []
    定时器 = 延时执行(0, lambda: 线程名.append(current_thread().name))
    定时器.join(timeout=2)
    print("回调线程", 线程名, "调用线程", current_thread().name)

    print("示例5：延时时间无效")
    try:
        延时执行(-1, print, "不会执行")
    except ValueError as 错误:
        print(错误)

    print("示例6：应用场景：订单提前完成，改发完成通知")
    通知 = []
    超时提醒 = 延时执行(3600, 通知.append, "订单 A12 即将超时")
    超时提醒.cancel()
    超时提醒.join(timeout=2)
    完成通知 = 延时执行(0.01, 通知.append, "订单 A12 已完成")
    完成通知.join(timeout=2)
    print(通知)
