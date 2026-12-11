def 多进程_队列_取出(多进程队列对象, 超时=None):
    """功能说明:
        从多进程队列中取出一个元素。

    参数：
        - 多进程队列对象：由“多进程_队列_创建”返回的队列或具有相同接口的对象。
        - 超时：最多等待的秒数，可为小数。默认 None 会一直等待元素到达。

    返回：
        - 取出的元素，如果成功
        - 超时或读取失败返回 None。如果实际存入的元素是 None，返回值也为 None。
    """
    try:
        item = 多进程队列对象.get(timeout=超时)
        return item
    except Exception:
        return None


if __name__ == "__main__":
    from queue import Queue

    队列 = Queue(maxsize=2)
    print("示例1：先进先出")
    队列.put("首单")
    print(多进程_队列_取出(队列, 0))

    print("示例2：空队列不等待")
    print(多进程_队列_取出(队列, 0))

    print("示例3：支持结构化数据")
    队列.put({"金额": 18})
    print(多进程_队列_取出(队列, 0))

    print("示例4：存入的 None 也是有效值")
    队列.put(None)
    print(多进程_队列_取出(队列, 0))

    print("示例5：无效对象")
    print(多进程_队列_取出(None, 0))

    print("示例6：应用场景：按入队顺序汇总金额")
    队列.put(12)
    队列.put(18)
    金额 = [多进程_队列_取出(队列, 0) for _ in range(2)]
    print(sum(金额))
