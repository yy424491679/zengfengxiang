"""按完成通知顺序获取 Future，支持线程池与进程池。"""

from __future__ import annotations

from collections.abc import Generator, Iterable
from concurrent.futures import Future, TimeoutError
from queue import Empty, SimpleQueue
from threading import RLock
from time import monotonic
from typing import TypeVar
from weakref import WeakKeyDictionary, WeakSet

_结果 = TypeVar("_结果")
# Future 没有移除完成回调的接口。重复等待同一任务时共享一个回调；
# 两侧均为弱引用，迭代器超时或提前关闭后不会被未完成的任务留住。
_等候信箱 = WeakKeyDictionary()
_通知锁 = RLock()
_统一回调 = None


def 按完成顺序取任务(任务集合: Iterable[Future[_结果]],
             超时秒数: float | None = None) -> Generator[Future[_结果], None, None]:
    """返回一个迭代器，哪个任务先发出完成通知就先交出哪个 Future。

    功能说明:
        可用于逐项更新进度。

    Args:
        任务集合 (Iterable[Future[_结果]]): 同一个 Future 重复传入只交出一次。已完成、失败或已取消的任务都可领取。
        超时秒数 (float | None): 从调用本函数时起计算整组等待预算，默认 None 表示一直等。
            传 0 可立即取走已经就绪的任务。遇到仍需等待的任务时抛出 TimeoutError。

    Returns:
        Generator[Future[_结果], None, None]: 每次迭代返回原生 Future。读取其 result() 才会得到业务结果、原始异常或 CancelledError。
        调用前已经完成的任务可以立即领取，顺序不代表它们在过去的实际完成顺序。
        中途结束迭代不会取消尚未结束的任务。
    """
    截止时刻 = None if 超时秒数 is None else monotonic() + 超时秒数
    任务列表 = tuple(dict.fromkeys(任务集合))
    未领取 = set(任务列表)
    信箱 = SimpleQueue()

    global _统一回调
    with _通知锁:
        if _统一回调 is None:
            def 通知完成(任务):
                with _通知锁:
                    for 收件箱 in _等候信箱.pop(任务, ()):
                        收件箱.put(任务)

            # Future 可能在完成后保留回调；所有任务复用一个不引用迭代器的函数。
            _统一回调 = 通知完成

        for 任务 in 任务列表:
            if 任务.done():
                信箱.put(任务)
                continue
            收件人 = _等候信箱.get(任务)
            if 收件人 is None:
                _等候信箱[任务] = WeakSet([信箱])
                # 注册时若任务刚好结束，Future 会立即调用回调。
                任务.add_done_callback(_统一回调)
            else:
                收件人.add(信箱)

    def 领取():
        while 未领取:
            剩余秒数 = None if 截止时刻 is None else max(0.0, 截止时刻 - monotonic())
            try:
                任务 = 信箱.get(timeout=剩余秒数)
            except Empty:
                raise TimeoutError(f"仍有 {len(未领取)} 个任务未领取") from None
            未领取.remove(任务)
            yield 任务

    return 领取()


if __name__ == "__main__":
    from concurrent.futures import CancelledError, ThreadPoolExecutor

    print("示例1：先完成第二项，就先收到第二项")
    第一项, 第二项 = Future(), Future()
    就绪顺序 = 按完成顺序取任务([第一项, 第二项])
    第二项.set_result("第二项")
    第一项.set_result("第一项")
    print([项.result() for 项 in 就绪顺序])

    print("示例2：空任务集合")
    print(list(按完成顺序取任务([])))

    print("示例3：重复的任务只领取一次")
    print(len(list(按完成顺序取任务([第一项, 第一项]))))

    print("示例4：零秒等待未完成的任务会超时")
    try:
        next(按完成顺序取任务([Future()], 超时秒数=0))
    except TimeoutError:
        print("还没有就绪的任务")

    print("示例5：取消任务也会发出完成通知")
    已取消 = Future()
    通知 = 按完成顺序取任务([已取消])
    已取消.cancel()
    try:
        next(通知).result()
    except CancelledError:
        print("收到取消通知")

    print("示例6：应用场景，逐项汇报订单数据的校验进度")
    with ThreadPoolExecutor(max_workers=2) as 池:
        订单 = {"A": "12", "B": "无效", "C": "18"}
        任务表 = {池.submit(int, 文本): 编号 for 编号, 文本 in 订单.items()}
        for 序号, 项 in enumerate(按完成顺序取任务(任务表), start=1):
            try:
                print(序号, 任务表[项], "数量", 项.result())
            except ValueError:
                print(序号, 任务表[项], "数量待核对")
