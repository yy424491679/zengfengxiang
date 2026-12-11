def 多进程_等待进程运行结束_列表(进程对象列表):
    """功能说明:
        等待进程对象列表中的所有进程运行结束。

    参数：
        - 进程对象列表：需要等待的进程对象列表
    """
    for 进程 in 进程对象列表:
        进程.join()


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟进程对象，不会启动或停止本机进程。
    任务 = Mock(pid=120, exitcode=None)
    任务.is_alive.return_value = True
    print("示例1：等待一项")
    多进程_等待进程运行结束_列表([任务])
    print(任务.join.call_count)

    print("示例2：空列表立即返回")
    print(多进程_等待进程运行结束_列表([]))

    print("示例3：迭代器也可以使用")
    多进程_等待进程运行结束_列表(iter([任务]))
    print(任务.join.call_count)

    print("示例4：等待两项")
    另一项 = Mock()
    多进程_等待进程运行结束_列表([任务, 另一项])
    print(另一项.join.called)

    print("示例5：无效作业抛出异常")
    try:
        多进程_等待进程运行结束_列表([None])
    except AttributeError as 错误:
        print(错误)

    print("示例6：应用场景：全部结束后汇总两班结果")
    早班, 晚班 = Mock(exitcode=0), Mock(exitcode=1)
    多进程_等待进程运行结束_列表([早班, 晚班])
    print([项.exitcode for 项 in (早班, 晚班)])
