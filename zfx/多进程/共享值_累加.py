def 共享值_累加(共享值, 增量=1):
    """在共享值的锁内一次完成读取、加减和写回，返回写回后的数值。

    功能说明:
        在共享值的锁内一次完成读取、加减和写回，返回写回后的数值。

    Args:
        共享值 (multiprocessing.sharedctypes.Synchronized): 由创建共享值或 multiprocessing.Value 返回的带锁数值对象。
        增量 (int | float): 默认为 1。负数表示扣减，零表示在锁内读取。

    Returns:
        int | float: 返回共享内存中实际保存的新数值。缺少锁、类型不匹配等情况抛出异常。计算结果须在共享数值类型可表示的范围内。其他工作进程也应使用同一把锁更新。
    """
    with 共享值.get_lock():
        原始值 = 共享值.get_obj()
        原始值.value += 增量
        return 原始值.value


if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    上下文 = multiprocessing.get_context("spawn")

    print("示例1：登记一次完成")
    计数 = 上下文.Value("q", 0)
    print(共享值_累加(计数))

    print("示例2：一次登记五项")
    print(共享值_累加(计数, 5))

    print("示例3：撤销一项")
    print(共享值_累加(计数, -1))

    print("示例4：读取同一时刻的总数")
    print(共享值_累加(计数, 0))

    print("示例5：普通整数没有进程锁")
    try:
        共享值_累加(7)
    except AttributeError:
        print("需要先创建带锁的共享值")

    print("示例6：由两个工作进程登记各自完成的份数")
    总份数 = 上下文.Value("q", 0)
    作业列表 = [上下文.Process(target=共享值_累加, args=(总份数, 份数)) for 份数 in (7, 12)]
    for 作业 in 作业列表:
        作业.start()
    for 作业 in 作业列表:
        作业.join()
    if all(作业.exitcode == 0 for 作业 in 作业列表):
        print("共完成", 共享值_累加(总份数, 0), "份")
