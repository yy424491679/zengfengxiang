from typing import List, Optional
import threading

def 等待线程结束_批量(线程列表: List[threading.Thread], 超时时间: Optional[float] = None) -> None:
    """
    批量等待多个线程执行完毕。

    功能说明:
        用于一次性等待多个线程完成，可配合“启动线程_批量()”使用。
        函数按列表顺序逐个等待。未指定超时时间时，会一直等到各线程结束。

    参数：
        线程列表 (List[threading.Thread]):
            要等待的线程对象列表。

        超时时间 (float, 可选):
            每个线程分别计算的最长等待秒数，默认 None 表示一直等待；总耗时可能超过此值。

    返回值：
        None

    注意事项：
        - 若某线程在超时前未结束，不会强制终止，仅跳过等待。
        - 返回后可用线程对象的 is_alive() 检查线程是否仍在运行。即使是守护线程，也可以等待其完成。
        - 若要统计执行进度，可在循环中加入打印逻辑。

    用法示例（非交互）：
        线程们 = 启动线程_批量(任务函数, 参数列表)
        等待线程结束_批量(线程们)
    """
    for 线程 in 线程列表:
        if isinstance(线程, threading.Thread):
            线程.join(timeout=超时时间)


if __name__ == "__main__":
    from threading import Event, Thread

    完成 = Thread(target=lambda: None)
    完成.start()
    完成.join()
    print("示例1：等待已完成的作业")
    print(等待线程结束_批量([完成]))

    print("示例2：零秒检查")
    print(等待线程结束_批量([完成], 0))

    print("示例3：忽略非线程对象")
    print(等待线程结束_批量([None]))

    print("示例4：模拟尚未完成的任务")
    闸门 = Event()
    作业 = Thread(target=闸门.wait, daemon=True)
    作业.start()
    try:
        等待线程结束_批量([作业], 0)
        print(作业.is_alive())
    finally:
        闸门.set()
        作业.join()

    print("示例5：未启动的线程会报错")
    try:
        等待线程结束_批量([Thread()])
    except RuntimeError as 错误:
        print(错误)

    print("示例6：应用场景：核对打包清单是否已经生成")
    清单 = []
    报告 = Thread(target=清单.append, args=("日报.csv",))
    报告.start()
    等待线程结束_批量([报告])
    print("已生成", 清单)
