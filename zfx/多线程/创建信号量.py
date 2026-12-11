from threading import BoundedSemaphore, Semaphore


def 创建信号量(初始数量: int = 1, *, 有界: bool = False) -> Semaphore:
    """创建一组可同时使用的许可。

    功能说明:
        例如初始数量为 2 时，两个线程可以同时使用资源，第三个需要等待许可归还。

    Args:
        初始数量 (int): 非负整数，默认为 1。初始数量为 0 时，先由其他线程 release() 提供许可方可获取。
        有界 (bool): 默认 False，普通信号量允许增加许可。传入 True 后，总许可不能超过初始数量，
            适合检查资源是否被重复归还。

    Returns:
        Semaphore: 返回标准库 Semaphore 或 BoundedSemaphore。可用 with 自动获取并归还许可，
        或用 acquire(timeout=秒数) 为等待设置时限。

    Raises:
        TypeError: 类型错误时抛出 TypeError。
        ValueError: 初始数量为负数时抛出 ValueError。
    """
    if isinstance(初始数量, bool) or not isinstance(初始数量, int):
        raise TypeError("初始数量应为整数")
    if 初始数量 < 0:
        raise ValueError("初始数量不能为负数")
    if not isinstance(有界, bool):
        raise TypeError("有界应为布尔值")
    return BoundedSemaphore(初始数量) if 有界 else Semaphore(初始数量)


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor

    print("示例1：借用再归还一个许可")
    许可 = 创建信号量()
    with 许可:
        print("正在使用设备")

    print("示例2：两个许可都被占用时立即返回")
    许可 = 创建信号量(2)
    with 许可, 许可:
        print(许可.acquire(blocking=False))

    print("示例3：先通知，后领取许可")
    通知 = 创建信号量(0)
    print(通知.acquire(timeout=0.01))
    通知.release()
    print(通知.acquire(timeout=0.01))

    print("示例4：有界信号量可以发现重复归还")
    许可 = 创建信号量(1, 有界=True)
    try:
        许可.release()
    except ValueError:
        print("没有借出的许可可以归还")

    print("示例5：许可数量不能为负数")
    try:
        创建信号量(-1)
    except ValueError as 错误:
        print(错误)

    print("示例6：应用场景：四个任务共用两个导出位置")
    导出位置 = 创建信号量(2, 有界=True)

    def 导出(文件名):
        with 导出位置:
            return 文件名 + " 已导出"

    with ThreadPoolExecutor(max_workers=4) as 池:
        print(list(池.map(导出, ["一月", "二月", "三月", "四月"], timeout=3)))
