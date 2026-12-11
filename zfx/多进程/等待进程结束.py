if __package__:
    from .等待多个进程结束 import 等待多个进程结束 as _等待多个进程结束
else:
    from 等待多个进程结束 import 等待多个进程结束 as _等待多个进程结束


def 等待进程结束(进程对象, 超时秒数=None):
    """等待当前进程启动的一个子进程退出。

    功能说明:
        到达时限后会返回，子进程可以继续运行。

    Args:
        进程对象 (multiprocessing.Process): 已经启动的 Process 对象。
        超时秒数 (float | None): 默认 None，一直等待。0 立即检查，正数按秒计算，可以包含小数。

    Returns:
        bool: 子进程已退出时返回 True，包括发生错误后退出的情况。到期仍在运行时返回 False。退出是否成功可在结束后查看 exitcode。尚未启动的子进程会抛出 ValueError。输入非法或对象已关闭也会抛出异常。
    """
    return _等待多个进程结束((进程对象,), 超时秒数)


if __name__ == "__main__":
    import multiprocessing
    import sys
    multiprocessing.freeze_support()
    上下文 = multiprocessing.get_context("spawn")

    print("示例1：等待普通计算任务")
    进程 = 上下文.Process(target=abs, args=(-2,))
    进程.start()
    print(等待进程结束(进程))

    print("示例2：已结束时立即返回")
    print(等待进程结束(进程, 0))

    print("示例3：时限很短时暂时返回")
    放行 = 上下文.Event()
    进程 = 上下文.Process(target=放行.wait, args=(5,))
    进程.start()
    try:
        print(等待进程结束(进程, 超时秒数=0.01))
    finally:
        放行.set()
        进程.join()

    print("示例4：不能等待尚未启动的进程")
    try:
        等待进程结束(上下文.Process(), 0)
    except ValueError as 错误:
        print(错误)

    print("示例5：没有负数等待时间")
    try:
        等待进程结束(进程, -1)
    except ValueError as 错误:
        print(错误)

    print("示例6：根据已结束任务的退出代码生成处理结果")
    进程 = 上下文.Process(target=sys.exit, args=(4,), name="统计日报")
    进程.start()
    if 等待进程结束(进程):
        print(进程.name, "成功" if 进程.exitcode == 0 else f"需要重试，退出码 {进程.exitcode}")
