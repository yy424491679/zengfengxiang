import multiprocessing


def 启动进程(目标函数, *参数, 名称=None, 守护=False, 关键字参数=None, 启动方式=None):
    """启动一个子进程，立刻返回进程对象。

    功能说明:
        适合需要单独命名、查看退出状态的任务。

    Args:
        目标函数 (Callable): 可传给子进程运行的函数。
        *参数 (Any): 按顺序传给目标函数的位置参数，无参数时省略。
        名称 (str | None): 进程名，默认由 multiprocessing 生成。
        守护 (bool): 默认 False，True 表示守护子进程。守护进程不能再创建子进程。
        关键字参数 (dict | None): 传给目标函数的字典，例如 {"reverse": True}。
        启动方式 (str | None): 可传 "spawn"。传递事件、锁、队列时用相同的启动方式创建它们。

    Returns:
        multiprocessing.Process: 返回已启动的 Process。启动失败直接抛出异常。目标函数内部的错误在子进程中发生，需要 join() 后通过 exitcode 判断任务是否正常完成。任务返回值可通过队列传回。
    """
    if not callable(目标函数):
        raise TypeError("目标函数必须可调用")
    if not isinstance(守护, bool):
        raise TypeError("守护必须是布尔值")
    if 名称 is not None and not isinstance(名称, str):
        raise TypeError("名称必须是字符串或 None")
    if 关键字参数 is not None and not isinstance(关键字参数, dict):
        raise TypeError("关键字参数必须是字典或 None")
    上下文 = multiprocessing.get_context(启动方式)
    进程 = 上下文.Process(
        target=目标函数, args=参数, kwargs=关键字参数 or {}, name=名称, daemon=守护
    )
    进程.start()
    return 进程


if __name__ == "__main__":
    multiprocessing.freeze_support()

    print("示例1：启动无参数任务并等待结束")
    进程 = 启动进程(int)
    进程.join()
    print("退出码", 进程.exitcode)

    print("示例2：同时传入位置参数和关键字参数")
    进程 = 启动进程(print, "日报", 12, 关键字参数={"sep": " / "})
    进程.join()

    print("示例3：指定便于查看的进程名称")
    进程 = 启动进程(abs, -2, 名称="计算差额", 启动方式="spawn")
    进程.join()
    print(进程.name, 进程.exitcode)

    print("示例4：目标须为函数")
    try:
        启动进程(42)
    except TypeError as 错误:
        print(错误)

    print("示例5：关键字参数不能用列表代替")
    try:
        启动进程(print, 关键字参数=["sep", "/"])
    except TypeError as 错误:
        print(错误)

    print("示例6：子进程将结算单交给主进程")
    队列 = multiprocessing.get_context("spawn").Queue()
    try:
        作业 = 启动进程(队列.put, {"班次": "早班", "金额": 30}, 名称="提交结算", 启动方式="spawn")
        print("收到", 队列.get(timeout=10))
        作业.join()
        print(作业.name, "退出码", 作业.exitcode)
    finally:
        队列.close()
        队列.join_thread()
