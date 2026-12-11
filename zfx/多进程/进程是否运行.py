def 进程是否运行(进程对象):
    """查看调用者创建的进程在查询时是否仍在运行。

    功能说明:
        查看调用者创建的进程在查询时是否仍在运行。

    Args:
        进程对象 (multiprocessing.Process): 由启动进程或 multiprocessing.Process 创建的对象。

    Returns:
        bool: 运行中返回 True，尚未启动或已经退出返回 False。输入不支持进程接口或对象已关闭时抛出异常。进程状态可能随时变化，需要确认结束时使用等待进程结束。
    """
    return 进程对象.is_alive()


if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    上下文 = multiprocessing.get_context("spawn")

    print("示例1：尚未启动")
    print(进程是否运行(上下文.Process(target=int)))

    print("示例2：子进程正在等待许可")
    许可 = 上下文.Event()
    作业 = 上下文.Process(target=许可.wait, args=(5,))
    作业.start()
    try:
        print(进程是否运行(作业))
    finally:
        许可.set()
        作业.join()

    print("示例3：正常结束后")
    print(进程是否运行(作业))

    print("示例4：已关闭对象不能再查询")
    作业.close()
    try:
        进程是否运行(作业)
    except ValueError as 错误:
        print(错误)

    print("示例5：输入不是进程对象")
    try:
        进程是否运行(None)
    except AttributeError:
        print("请传入进程对象")

    print("示例6：给作业面板区分等候启动和正在执行的任务")
    许可 = 上下文.Event()
    日报 = 上下文.Process(target=许可.wait, args=(5,), name="日报")
    周报 = 上下文.Process(target=int, name="周报")
    日报.start()
    try:
        for 作业 in (日报, 周报):
            print(作业.name, "运行中" if 进程是否运行(作业) else "尚未启动")
    finally:
        许可.set()
        日报.join()
