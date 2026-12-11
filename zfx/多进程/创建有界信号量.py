import multiprocessing


def 创建有界信号量(初始值=1, *, 启动方式=None):
    """限制多个进程同时使用同一资源的数量。

    功能说明:
        每次 acquire() 占用一个名额，release() 归还。

    Args:
        初始值 (int): 正整数，表示初始可用名额及上限。默认 1。
        启动方式 (str | None): 默认采用平台设置，可指定 "spawn"，与创建子进程的方式保持一致。

    Returns:
        multiprocessing.synchronize.BoundedSemaphore: 返回进程有界信号量。使用 with 会在离开代码块时归还名额。非法初始值或启动方式会抛出异常。macOS 上原生实现可能无法检测多余的 release()。
    """
    if isinstance(初始值, bool) or not isinstance(初始值, int) or 初始值 < 1:
        raise ValueError("初始值必须是正整数")
    return multiprocessing.get_context(启动方式).BoundedSemaphore(初始值)


if __name__ == "__main__":
    print("示例1：保护一份独占资源")
    名额 = 创建有界信号量()
    with 名额:
        print("可以使用资源")

    print("示例2：两个名额均被占用后立即尝试")
    名额 = 创建有界信号量(2)
    with 名额, 名额:
        print(名额.acquire(block=False))

    print("示例3：唯一的名额被占用后等待超时")
    名额 = 创建有界信号量(1)
    with 名额:
        print(名额.acquire(timeout=0.01))

    print("示例4：释放后可以再次占用")
    名额 = 创建有界信号量(1)
    with 名额:
        pass
    if 名额.acquire(timeout=0.1):
        print("再次取得名额")
        名额.release()

    print("示例5：拒绝负数容量")
    try:
        创建有界信号量(-1)
    except ValueError as 错误:
        print(错误)

    print("示例6：准备写入时检查两个输出通道")
    通道 = 创建有界信号量(2, 启动方式="spawn")
    正在写入 = []
    try:
        for 报表 in ["日报", "周报", "月报"]:
            if 通道.acquire(block=False):
                正在写入.append(报表)
            else:
                print(报表, "稍后重试")
        print("已分配通道", 正在写入)
    finally:
        for 报表 in 正在写入:
            通道.release()
