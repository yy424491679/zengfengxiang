import multiprocessing


def 创建停止事件(*, 启动方式=None):
    """创建一个初始为未设置的进程事件。

    功能说明:
        主进程调用 set() 后，子进程可以结束等待或退出循环。

    Args:
        启动方式 (str | None): 例如 "spawn"，应与接收事件的进程使用同一上下文。

    Returns:
        multiprocessing.synchronize.Event: 返回 multiprocessing 的事件对象。is_set() 查看标记，wait(秒数) 等待标记，clear() 复位。启动方式无效时抛出 ValueError。

    Notes:
        子进程需要主动检查或等待事件。父进程应在创建子进程时把事件交给它。
        对进程池可通过初始化函数传入，不能作为普通任务参数发给已经运行的工作进程。
    """
    return multiprocessing.get_context(启动方式).Event()


if __name__ == "__main__":
    multiprocessing.freeze_support()

    print("示例1：初始状态")
    停止 = 创建停止事件()
    print(停止.is_set())

    print("示例2：发出停止请求")
    停止 = 创建停止事件()
    停止.set()
    print(停止.is_set())

    print("示例3：在限定时间内没有收到请求")
    print(创建停止事件().wait(0.01))

    print("示例4：复位已设置的事件")
    停止 = 创建停止事件()
    停止.set()
    停止.clear()
    print(停止.is_set())

    print("示例5：错误的启动方式")
    try:
        创建停止事件(启动方式="未知")
    except ValueError as 错误:
        print(错误)

    print("示例6：通知等待中的工作进程结束")
    上下文 = multiprocessing.get_context("spawn")
    停止 = 创建停止事件(启动方式="spawn")
    作业 = 上下文.Process(target=停止.wait, args=(5,), name="等待停止信号")
    作业.start()
    停止.set()
    作业.join()
    print(作业.name, "正常结束", 作业.exitcode == 0)
