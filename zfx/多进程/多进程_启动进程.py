import multiprocessing


def 多进程_启动进程(目标函数, 元组参数):
    """功能说明:
        启动一个新的进程并返回进程对象。

    参数：
        - 执行体：要在子进程中运行的函数
        - 参数传递：传递给函数的参数，必须是元组形式

    返回：
        - 进程对象，如果进程启动失败则返回 None

    使用例程：
    if __name__ == "__main__":
        进程对象 = 进程_启动进程(目标函数, (队列对象,"123",456))

    小提示：
    程序必需要在保护块下进行启动，否则会出现无限递归问题导致异常,元组成员数有多少个，目标函数接收的参数就应该有多少个
    """
    try:
        # 创建一个进程
        p = multiprocessing.Process(target=目标函数, args=元组参数)

        # 启动进程
        p.start()

        return p
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import patch

    # 替换进程构造器，查看传入的任务参数，不创建真实子进程。
    with patch.object(multiprocessing, "Process") as 构造器:
        print("示例1：启动无参数任务")
        作业 = 多进程_启动进程(print, ())
        print(作业.start.called)

        print("示例2：传入一个参数")
        多进程_启动进程(print, ("日报",))
        print(构造器.call_args.kwargs["args"])

        print("示例3：多个参数")
        多进程_启动进程(pow, (2, 3))
        print(构造器.call_args.kwargs["args"])

        print("示例4：模拟启动失败")
        构造器.return_value.start.side_effect = OSError("不可用")
        print(多进程_启动进程(print, ()))

        print("示例5：创建进程时抛出异常")
        构造器.side_effect = RuntimeError("未就绪")
        print(多进程_启动进程(print, ()))

        print("示例6：应用场景：登记两个班次的任务")
        构造器.side_effect = None
        构造器.return_value.start.side_effect = None
        for 班次 in ("早班", "晚班"):
            作业 = 多进程_启动进程(print, (班次,))
            print(班次, 作业 is not None)
