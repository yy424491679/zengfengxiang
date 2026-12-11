from threading import Event


def 创建停止事件(初始已设置: bool = False) -> Event:
    """创建供线程共享的停止通知。

    功能说明:
        调用 set() 发出通知，工作线程通过 is_set() 或 wait() 检查并自行退出。

    Args:
        初始已设置 (bool): 默认 False，表示尚未请求停止。设为 True 时，创建的事件立即处于已通知状态。

    Returns:
        Event: 返回 threading.Event。wait(秒数) 在指定时间内收到通知时返回 True，
        到时仍未收到则返回 False。clear() 可在上一批工作结束后重置事件。

    Raises:
        TypeError: 初始已设置必须为布尔值，否则抛出 TypeError。
    """
    if not isinstance(初始已设置, bool):
        raise TypeError("初始已设置应为布尔值")
    事件 = Event()
    if 初始已设置:
        事件.set()
    return 事件


if __name__ == "__main__":
    from threading import Thread

    print("示例1：新事件尚未发出停止通知")
    print(创建停止事件().is_set())

    print("示例2：从已停止状态开始")
    print(创建停止事件(初始已设置=True).wait(timeout=0))

    print("示例3：等待超时时任务仍可继续")
    事件 = 创建停止事件()
    print(事件.wait(timeout=0.01))

    print("示例4：工作结束后为下一批任务重置通知")
    事件 = 创建停止事件(True)
    事件.clear()
    print(事件.is_set())

    print("示例5：初始状态应使用布尔值")
    try:
        创建停止事件("停止")
    except TypeError as 错误:
        print(错误)

    print("示例6：应用场景：通知后台巡检线程收尾")
    停止 = 创建停止事件()
    记录 = []

    def 巡检():
        if 停止.wait(timeout=2):
            记录.append("收到通知，巡检已收尾")

    后台 = Thread(target=巡检)
    后台.start()
    停止.set()
    后台.join(timeout=3)
    print(记录, "线程已结束", not 后台.is_alive())
