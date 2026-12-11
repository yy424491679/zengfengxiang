import math
from queue import Empty
from typing import Any


def 队列_尝试取出(队列, 超时秒数: float | None = 0) -> tuple[bool, Any]:
    """从线程队列或进程队列读取一条消息，同时报告是否真的读到了数据。

    功能说明:
        从线程队列或进程队列读取一条消息，同时报告是否真的读到了数据。

    Args:
        队列 (queue.Queue): 支持 get(block=False) 和 get(timeout=秒数) 的队列，例如
            queue.Queue 或 multiprocessing.Queue。
        超时秒数 (float | None): 默认 0，立即尝试。正数表示最多等待的秒数，None 表示持续等待。

    Returns:
        tuple[bool, Any]: 读到消息时返回 (True, 消息)，包括有效消息 (True, None)。
        队列为空且等待时限已到时返回 (False, None)。该结果只反映本次读取。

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
            return True, 队列.get(block=False)
        return True, 队列.get(timeout=超时秒数)
    except Empty:
        return False, None


if __name__ == "__main__":
    import multiprocessing
    from queue import Queue

    信箱 = Queue()
    print("示例1：从线程队列读取一条普通消息")
    信箱.put("就绪")
    print(队列_尝试取出(信箱))

    print("示例2：None 本身也可以是一条有效消息")
    信箱.put(None)
    print(队列_尝试取出(信箱))  # (True, None)

    print("示例3：已经读空的队列")
    print(队列_尝试取出(信箱))  # (False, None)

    print("示例4：最多等 0.01 秒再返回")
    print(队列_尝试取出(信箱, 超时秒数=0.01))

    print("示例5：负数超时会抛出异常")
    try:
        队列_尝试取出(信箱, -1)
    except ValueError as 错误:
        print(错误)

    print("示例6：应用场景，收齐报表后识别进程队列里的结束标记")
    报表队列 = multiprocessing.get_context("spawn").Queue()
    try:
        for 名称 in ["日报", "周报", None]:
            报表队列.put(名称)
        报表 = []
        while True:
            取到, 名称 = 队列_尝试取出(报表队列, 超时秒数=5)
            if not 取到:
                raise TimeoutError("未收到报表结束标记")
            if 名称 is None:
                break
            报表.append(名称)
        print("收到报表", 报表)
    finally:
        报表队列.close()
        报表队列.join_thread()
