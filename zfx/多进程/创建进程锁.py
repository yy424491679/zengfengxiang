import multiprocessing


def 创建进程锁(可重入=False, *, 启动方式=None):
    """创建一把进程之间共用的锁，用于保护共享数据的更新。

    功能说明:
        推荐用 with 自动释放锁。

    Args:
        可重入 (bool): 默认 False，一次只能取得一次锁。True 使用 RLock，持有锁的线程可以重复取得它。
        启动方式 (str | None): 可指定 "spawn"。把锁传给子进程时，使用同一启动方式。

    Returns:
        multiprocessing.synchronize.Lock | multiprocessing.synchronize.RLock: 返回 multiprocessing 的 Lock 或 RLock。错误的类型或启动方式会抛出异常。
    """
    if not isinstance(可重入, bool):
        raise TypeError("可重入必须是布尔值")
    上下文 = multiprocessing.get_context(启动方式)
    return 上下文.RLock() if 可重入 else 上下文.Lock()


if __name__ == "__main__":
    print("示例1：保护一段修改操作")
    锁 = 创建进程锁()
    with 锁:
        print("已取得锁")

    print("示例2：普通锁已经被占用时立即返回")
    锁 = 创建进程锁()
    with 锁:
        print(锁.acquire(block=False))

    print("示例3：可重入锁适合嵌套调用")
    锁 = 创建进程锁(可重入=True)
    with 锁:
        with 锁:
            print("同一执行方可以进入两层")

    print("示例4：有限等待")
    锁 = 创建进程锁()
    with 锁:
        print(锁.acquire(timeout=0.01))

    print("示例5：拒绝用文本代替布尔值")
    try:
        创建进程锁("是")
    except TypeError as 错误:
        print(错误)

    print("示例6：共享账本内的余额和笔数须同时更新")
    上下文 = multiprocessing.get_context("spawn")
    账本 = 上下文.Array("q", [0, 0], lock=False)
    锁 = 创建进程锁(启动方式="spawn")
    for 金额 in (20, 35):
        with 锁:
            账本[0] += 金额
            账本[1] += 1
    print("合计", 账本[0], "笔数", 账本[1])
