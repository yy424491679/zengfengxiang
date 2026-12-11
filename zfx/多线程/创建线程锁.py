from _thread import LockType, RLock as 可重入锁类型
from threading import Lock, RLock


def 创建线程锁(可重入: bool = False) -> LockType | 可重入锁类型:
    """创建一把供同一进程内的线程共用的锁，使同一时间只有一个线程修改受保护的数据。

    功能说明:
        创建一把供同一进程内的线程共用的锁，使同一时间只有一个线程修改受保护的数据。

    Args:
        可重入 (bool): 默认 False，创建普通锁。传入 True 后，持锁线程可再次获取同一把锁。

    Returns:
        LockType | RLock: 返回支持 with、acquire 和 release 的锁对象。每次调用都返回一把新锁；
        处理同一份共享数据时，应把同一个锁对象交给各线程。

    Raises:
        TypeError: 可重入必须为布尔值，否则抛出 TypeError。
    """
    if not isinstance(可重入, bool):
        raise TypeError("可重入应为布尔值")
    return RLock() if 可重入 else Lock()


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor

    print("示例1：用 with 保护一次写入")
    锁 = 创建线程锁()
    记录 = []
    with 锁:
        记录.append("已登记")
    print(记录)

    print("示例2：检查普通锁已被占用时能否立即获得")
    锁 = 创建线程锁(False)
    with 锁:
        print(锁.acquire(blocking=False))

    print("示例3：同一个线程可以重复进入可重入锁")
    锁 = 创建线程锁(可重入=True)
    with 锁:
        with 锁:
            print("已进入第二层")

    print("示例4：锁被占用时只等待一小段时间")
    锁 = 创建线程锁()
    with 锁:
        print(锁.acquire(timeout=0.01))

    print("示例5：错误参数")
    try:
        创建线程锁("是")
    except TypeError as 错误:
        print(错误)

    print("示例6：应用场景：多个线程累加同一本账")
    账本锁 = 创建线程锁()
    账本 = {"合计": 0}

    def 登记(金额):
        with 账本锁:
            账本["合计"] += 金额

    with ThreadPoolExecutor(max_workers=2) as 池:
        list(池.map(登记, [12, 18, 24], timeout=3))
    print(账本)
