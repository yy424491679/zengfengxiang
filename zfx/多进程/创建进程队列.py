import multiprocessing


def 创建进程队列(最大容量=0, *, 启动方式=None):
    """创建能在进程之间传递数据的队列，容量满时可在放入操作上设置超时。

    功能说明:
        创建能在进程之间传递数据的队列，容量满时可在放入操作上设置超时。

    Args:
        最大容量 (int): 非负整数。0 表示不设置应用层容量上限，正数限制队列中的条目数。
        启动方式 (str | None): 可选 "spawn"，建议与接收这个队列的子进程保持一致。

    Returns:
        multiprocessing.queues.Queue: 返回 multiprocessing.Queue。错误的容量或启动方式会抛出异常。

    Notes:
        项目需要能被 pickle 序列化。将队列作为启动参数传给子进程。父进程应先读完
        子进程要传回的数据，再 join 子进程。使用结束后调用 close() 和 join_thread()。
        put() 返回时，后台线程可能仍在传送数据，不能用 empty() 判定下一次取出必然成功。
    """
    if isinstance(最大容量, bool) or not isinstance(最大容量, int) or 最大容量 < 0:
        raise ValueError("最大容量必须是非负整数")
    return multiprocessing.get_context(启动方式).Queue(maxsize=最大容量)


if __name__ == "__main__":
    from queue import Empty, Full
    multiprocessing.freeze_support()

    print("示例1：传递一条消息")
    队列 = 创建进程队列()
    try:
        队列.put("日报")
        print(队列.get(timeout=2))
    finally:
        队列.close()
        队列.join_thread()

    print("示例2：满队列立即报告无法放入")
    队列 = 创建进程队列(1)
    try:
        队列.put("第一份")
        try:
            队列.put_nowait("第二份")
        except Full:
            print("没有空位")
        print(队列.get(timeout=2))
    finally:
        队列.close()
        队列.join_thread()

    print("示例3：空队列读取超时")
    队列 = 创建进程队列(1)
    try:
        try:
            队列.get(timeout=0.01)
        except Empty:
            print("暂时没有消息")
    finally:
        队列.close()
        队列.join_thread()

    print("示例4：队列也可以传递空值")
    队列 = 创建进程队列(2)
    try:
        队列.put(None)
        print(队列.get(timeout=2) is None)
    finally:
        队列.close()
        队列.join_thread()

    print("示例5：拒绝负数容量")
    try:
        创建进程队列(-2)
    except ValueError as 错误:
        print(错误)

    print("示例6：子进程提交一份结算记录")
    上下文 = multiprocessing.get_context("spawn")
    队列 = 创建进程队列(2, 启动方式="spawn")
    try:
        作业 = 上下文.Process(target=队列.put, args=({"班次": "早班", "金额": 36},))
        作业.start()
        try:
            记录 = 队列.get(timeout=10)
            print(记录["班次"], "合计", 记录["金额"])
        finally:
            作业.join()
    finally:
        队列.close()
        队列.join_thread()
