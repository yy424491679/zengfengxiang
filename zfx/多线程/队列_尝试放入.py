import math
from queue import Full
from typing import Any


def 队列_尝试放入(队列, 数据: Any, 超时秒数: float | None = 0) -> bool:
    """向线程队列或进程队列放入一条消息。

    功能说明:
        队列已满时，可立即返回或等待空位。

    Args:
        队列 (queue.Queue): 支持 put(数据, block=False) 和 put(数据, timeout=秒数) 的队列，
            例如 queue.Queue 或 multiprocessing.Queue。
        数据 (Any): 要放入的消息，允许 None。使用进程队列时，数据必须可以被 pickle 序列化。
        超时秒数 (float | None): 默认 0，立即尝试。正数表示最多等待的秒数，None 表示持续等待。

    Returns:
        bool: 队列接受消息时返回 True。队列已满且等待时限已到时返回 False，此条消息没有放入。
        进程队列由后台线程发送数据，返回 True 表示本地已接收，实际传输和处理可能稍后完成。

    Raises:
        TypeError: 超时类型不正确会抛出 TypeError，负数、无穷大、非数值 NaN 会抛出 ValueError。
        ValueError: 超时类型不正确会抛出 TypeError，负数、无穷大、非数值 NaN 会抛出 ValueError。
    """
    if 超时秒数 is not None:
        if isinstance(超时秒数, bool) or not isinstance(超时秒数, (int, float)):
            raise TypeError("超时秒数应为非负数或 None")
        if 超时秒数 < 0 or not math.isfinite(超时秒数):
            raise ValueError("超时秒数必须是有限的非负数")
    try:
        if 超时秒数 == 0:
            队列.put(数据, block=False)
        else:
            队列.put(数据, timeout=超时秒数)
    except Full:
        return False
    return True


if __name__ == "__main__":
    import multiprocessing
    from queue import Queue

    信箱 = Queue(maxsize=1)
    print("示例1：放入普通的线程消息")
    print(队列_尝试放入(信箱, "准备好"))

    print("示例2：队列满时立即返回 False")
    print(队列_尝试放入(信箱, "第二条消息"))

    print("示例3：等了 0.01 秒仍无空位")
    print(队列_尝试放入(信箱, "等待中的消息", 超时秒数=0.01))
    print("原有消息", 信箱.get_nowait())

    print("示例4：写入和读出真实的 None")
    print("已接受", 队列_尝试放入(信箱, None, 超时秒数=None))
    print("读到的确实是 None", 信箱.get_nowait() is None)

    print("示例5：错误的等待时间会抛出异常")
    try:
        队列_尝试放入(信箱, "消息", "1秒")
    except TypeError as 错误:
        print(错误)

    print("示例6：应用场景，将工单和结束标记送入有容量上限的进程队列")
    工单队列 = multiprocessing.get_context("spawn").Queue(3)
    try:
        消息列表 = [{"工单": 101}, {"工单": 102}, None]
        for 消息 in 消息列表:
            if not 队列_尝试放入(工单队列, 消息, 超时秒数=1):
                raise TimeoutError("工单未入队")
        for _ in 消息列表:
            消息 = 工单队列.get(timeout=5)
            if 消息 is None:
                print("收到结束标记")
            else:
                print("处理工单", 消息["工单"])
    finally:
        工单队列.close()
        工单队列.join_thread()
