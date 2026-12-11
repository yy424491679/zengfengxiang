import multiprocessing


def 创建共享值(类型码, 初始值=0, *, 启动方式=None):
    """在共享内存中保存一个值，让不同进程能够看到同一个变量。

    功能说明:
        默认附带可重入锁。

    Args:
        类型码 (str): 例如 "i" 表示 C int，"q" 表示有符号 64 位整数，"d" 表示双精度浮点数。
        初始值 (int | float): 与类型匹配的值，默认 0。数值范围取决于所选类型。
        启动方式 (str | None): 可传 "spawn"，须与接收共享值的进程使用同一上下文。

    Returns:
        multiprocessing.sharedctypes.SynchronizedBase: 返回带 value、get_lock() 的共享对象。类型码或初始值不合法时抛出异常。

    Notes:
        读和写是两个操作。多进程执行累加时，应在同一把锁内完成这两个操作。
        将共享值在创建进程时传入，或通过池的初始化函数传入。
    """
    return multiprocessing.get_context(启动方式).Value(类型码, 初始值)


if __name__ == "__main__":
    print("示例1：创建从零开始的整数计数")
    计数 = 创建共享值("q")
    print(计数.value)

    print("示例2：指定初始库存")
    库存 = 创建共享值("i", 15)
    print(库存.value)

    print("示例3：保存含小数的温度")
    温度 = 创建共享值("d", 21.5)
    温度.value = 22.25
    print(温度.value)

    print("示例4：把读取和累加放在同一个锁内")
    已完成 = 创建共享值("q", 6)
    with 已完成.get_lock():
        已完成.value += 3
    print(已完成.value)

    print("示例5：无法用文本初始化整数")
    try:
        创建共享值("i", "待填写")
    except TypeError as 错误:
        print(错误)

    print("示例6：在同一个临界区内检查并扣减库存")
    库存 = 创建共享值("q", 5, 启动方式="spawn")
    for 客户, 数量 in [("甲", 3), ("乙", 4)]:
        with 库存.get_lock():
            已接受 = 库存.value >= 数量
            if 已接受:
                库存.value -= 数量
            余量 = 库存.value
        print(客户, "已配货" if 已接受 else "库存不足", "剩余", 余量)
