from threading import Thread


def 线程是否运行(线程对象: Thread) -> bool:
    """检查一个线程此刻是否还在运行，包括正在等待事件或锁的线程。

    功能说明:
        检查一个线程此刻是否还在运行，包括正在等待事件或锁的线程。

    Args:
        线程对象 (Thread): threading.Thread 对象，也可以是“启动线程”返回的对象。

    Returns:
        bool: 已经启动且尚未结束时返回 True。还未启动、已经结束或传入非线程对象时返回 False。
        状态随时可能变化；需要确认任务完成时应调用 join。
    """
    return isinstance(线程对象, Thread) and 线程对象.is_alive()


if __name__ == "__main__":
    from threading import Event, current_thread

    print("示例1：当前线程处于运行状态")
    print(线程是否运行(current_thread()))

    print("示例2：创建后还未启动")
    print(线程是否运行(Thread(target=lambda: None)))

    print("示例3：线程正在等待通知")
    通知 = Event()
    线程 = Thread(target=通知.wait, args=(2,))
    线程.start()
    try:
        print(线程是否运行(线程))
    finally:
        通知.set()
        线程.join(timeout=3)

    print("示例4：已结束的线程")
    print(线程是否运行(线程))

    print("示例5：传入无效对象")
    print(线程是否运行(None))

    print("示例6：应用场景：汇总工作线程状态")
    已完成 = Thread(target=lambda: None, name="生成清单")
    已完成.start()
    已完成.join(timeout=3)
    等待开始 = Thread(name="发送清单")
    状态表 = {项.name: 线程是否运行(项) for 项 in (已完成, 等待开始, current_thread())}
    print(状态表)
