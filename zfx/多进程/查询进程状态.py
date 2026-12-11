def 查询进程状态(进程对象):
    """把一个进程的名称、PID、运行情况、退出代码和守护标记整理成字典。

    功能说明:
        把一个进程的名称、PID、运行情况、退出代码和守护标记整理成字典。

    Args:
        进程对象 (multiprocessing.Process): 由启动进程或 multiprocessing.Process 创建的对象，通常在创建它的进程中查询。

    Returns:
        dict[str, str | int | bool | None]: 字典包含 名称、PID、是否运行、退出代码、守护进程。尚未启动时 PID 与退出代码为None，运行中退出代码为 None，正常退出后为 0。状态是查询时的快照。传入已关闭的进程对象会抛出 ValueError。
    """
    运行中 = 进程对象.is_alive()
    退出代码 = 进程对象.exitcode
    return {
        "名称": 进程对象.name,
        "PID": 进程对象.pid,
        "是否运行": 运行中 and 退出代码 is None,
        "退出代码": 退出代码,
        "守护进程": 进程对象.daemon,
    }


if __name__ == "__main__":
    import multiprocessing
    import sys
    multiprocessing.freeze_support()
    上下文 = multiprocessing.get_context("spawn")

    print("示例1：查询尚未启动的进程")
    print(查询进程状态(上下文.Process(name="待分配")))

    print("示例2：查看守护标记")
    print(查询进程状态(上下文.Process(daemon=True))["守护进程"])

    print("示例3：正常退出")
    作业 = 上下文.Process(target=int)
    作业.start()
    作业.join()
    print(查询进程状态(作业)["退出代码"])

    print("示例4：保留非零退出代码")
    作业 = 上下文.Process(target=sys.exit, args=(7,))
    作业.start()
    作业.join()
    print(查询进程状态(作业)["退出代码"])

    print("示例5：对象关闭后不能继续查询")
    作业.close()
    try:
        查询进程状态(作业)
    except ValueError as 错误:
        print(错误)

    print("示例6：给不同结算任务整理结束状态")
    作业列表 = [上下文.Process(target=sys.exit, args=(代码,), name=名称)
                 for 名称, 代码 in [("日报", 0), ("月报", 3)]]
    for 作业 in 作业列表:
        作业.start()
    for 作业 in 作业列表:
        作业.join()
        状态 = 查询进程状态(作业)
        print(状态["名称"], "完成" if 状态["退出代码"] == 0 else "需要复查")
