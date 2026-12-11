"""取消尚未运行的任务。"""

from concurrent.futures import Future


def 取消任务(任务: Future) -> bool:
    """尝试撤回一个尚未开始的线程池或进程池任务。

    功能说明:
        尝试撤回一个尚未开始的线程池或进程池任务。

    Args:
        任务 (Future): 要取消的原生 Future。

    Returns:
        bool: 取消成功或先前已取消时返回 True。已经开始执行或已经执行完毕则返回 False。
        成功取消后，读取该任务的结果会抛出 CancelledError。
    """
    return 任务.cancel()


if __name__ == "__main__":
    from concurrent.futures import CancelledError, ThreadPoolExecutor
    from threading import Event

    print("示例1：取消仍在等待的任务")
    待处理 = Future()
    print(取消任务(待处理))

    print("示例2：再次取消同一个任务")
    print(取消任务(待处理))

    print("示例3：正在运行的任务无法撤回")
    运行中 = Future()
    运行中.set_running_or_notify_cancel()  # 构造一个确定已开始的示例状态
    print(取消任务(运行中))
    运行中.set_result(1)

    print("示例4：已经结束的任务保留原结果")
    print(取消任务(运行中), 运行中.result())

    print("示例5：读取被取消任务时处理异常")
    另一任务 = Future()
    取消任务(另一任务)
    try:
        另一任务.result()
    except CancelledError:
        print("此任务已撤回")

    print("示例6：应用场景，撤回排队中已经过期的订单")
    放行 = Event()
    with ThreadPoolExecutor(max_workers=1) as 池:
        首个任务 = 池.submit(放行.wait)
        try:
            订单任务 = {编号: 池.submit(str.upper, 编号) for 编号 in ["a01", "b02"]}
            print("撤回 a01", 取消任务(订单任务["a01"]))
        finally:
            放行.set()
        print("保留订单", 订单任务["b02"].result())
