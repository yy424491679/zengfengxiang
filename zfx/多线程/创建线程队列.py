from queue import Queue


def 创建线程队列(最大容量: int = 0) -> Queue:
    """创建线程之间传递数据的先进先出队列。

    功能说明:
        先放入的项目会先被取出。

    Args:
        最大容量 (int): 非负整数。默认 0 表示不限制容量，正整数限制尚未取出的项目数。

    Returns:
        Queue: 返回 queue.Queue。put 和 get 支持超时；put_nowait 遇到满队列抛出 queue.Full，
        get_nowait 遇到空队列抛出 queue.Empty。每取出并处理完一项，可调用一次 task_done，
        让等待全部任务完成的 join() 返回。

    Raises:
        TypeError: 类型错误时抛出 TypeError。
        ValueError: 容量为负数时抛出 ValueError。
    """
    if isinstance(最大容量, bool) or not isinstance(最大容量, int):
        raise TypeError("最大容量应为整数")
    if 最大容量 < 0:
        raise ValueError("最大容量不能为负数")
    return Queue(maxsize=最大容量)


if __name__ == "__main__":
    from queue import Empty, Full
    from threading import Thread

    print("示例1：按放入顺序取出")
    队列 = 创建线程队列()
    队列.put_nowait("早班")
    队列.put_nowait("晚班")
    print(队列.get_nowait(), 队列.get_nowait())

    print("示例2：项目可以是带字段的记录")
    队列 = 创建线程队列(1)
    队列.put_nowait({"订单": 12})
    print(队列.get_nowait())

    print("示例3：队列为空时立即返回控制权")
    try:
        创建线程队列().get_nowait()
    except Empty:
        print("还没有新任务")

    print("示例4：队列已满时给生产者反馈")
    队列 = 创建线程队列(1)
    队列.put_nowait("第一单")
    try:
        队列.put("第二单", timeout=0.01)
    except Full:
        print("等待下次重试")

    print("示例5：不接受负容量")
    try:
        创建线程队列(-1)
    except ValueError as 错误:
        print(错误)

    print("示例6：应用场景：由后台线程处理两笔订单")
    订单 = 创建线程队列(2)
    for 金额 in (12, 18):
        订单.put_nowait(金额)
    已处理 = []

    def 处理订单():
        for _ in range(2):
            金额 = 订单.get(timeout=1)
            try:
                已处理.append(金额)
            finally:
                订单.task_done()

    工作者 = Thread(target=处理订单)
    工作者.start()
    工作者.join(timeout=3)
    print("处理完成", 已处理)
