import threading
from typing import Optional


def 等待线程结束(线程对象: threading.Thread, 超时时间: Optional[float] = None) -> None:
    """
    等待指定线程执行完毕。

    功能说明:
        主程序会在这里暂停，直到目标线程执行完成或达到超时时间。
        守护线程和普通线程都可以等待。若需要确认任务完成，可在返回后用 is_alive() 检查。

    参数：
        线程对象 (threading.Thread):
            要等待的线程对象。

        超时时间 (float, 可选):
            最长等待秒数，默认 None 表示一直等到线程结束。
            若线程在超时前未结束，函数会直接返回，线程仍在后台运行。

    返回值：
        None

    注意事项：
        - 该函数只等待，不会强制终止线程。
        - 若线程执行中出现异常，异常会在线程内部输出，不会影响此函数。
        - 若要依次等待多个线程，请使用 `等待线程结束_批量()`。

    用法示例（非交互）：
        t = 启动线程(任务函数, "下载A")
        等待线程结束(t)  # 等待任务完成
    """
    if isinstance(线程对象, threading.Thread):
        线程对象.join(timeout=超时时间)


if __name__ == "__main__":
    from threading import Event, Thread

    完成 = Thread(target=lambda: None)
    完成.start()
    完成.join()
    print("示例1：等待已完成的作业")
    print(等待线程结束(完成))

    print("示例2：零秒检查")
    print(等待线程结束(完成, 0))

    print("示例3：忽略非线程对象")
    print(等待线程结束(None))

    print("示例4：模拟尚未完成的任务")
    闸门 = Event()
    作业 = Thread(target=闸门.wait, daemon=True)
    作业.start()
    try:
        等待线程结束(作业, 0)
        print(作业.is_alive())
    finally:
        闸门.set()
        作业.join()

    print("示例5：未启动的线程会报错")
    try:
        等待线程结束(Thread())
    except RuntimeError as 错误:
        print(错误)

    print("示例6：应用场景：核对打包清单是否已经生成")
    清单 = []
    报告 = Thread(target=清单.append, args=("日报.csv",))
    报告.start()
    等待线程结束(报告)
    print("已生成", 清单)
