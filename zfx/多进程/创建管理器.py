import multiprocessing


def 创建管理器(*, 启动方式=None):
    """启动管理器子进程，供多个工作进程通过代理共享字典、列表和队列。

    功能说明:
        启动管理器子进程，供多个工作进程通过代理共享字典、列表和队列。

    Args:
        启动方式 (str | None): 可设为 "spawn"。在 Windows 上请在主入口保护内创建管理器。

    Returns:
        multiprocessing.managers.SyncManager: 返回已启动的 SyncManager。推荐使用 with，离开时会关闭管理器。手动创建时应在 finally 中调用 shutdown()。启动方式无效时抛出 ValueError。

    Notes:
        代理通过进程间通信读写数据。退出上下文前先把要保留的结果复制为普通 dict 或 list。
        要求多个操作整体完成时，所有工作进程应共同使用同一把锁。
    """
    return multiprocessing.get_context(启动方式).Manager()


if __name__ == "__main__":
    multiprocessing.freeze_support()

    print("示例1：创建共享字典")
    with 创建管理器() as 管理器:
        字典 = 管理器.dict({"早班": 2})
        print(dict(字典))

    print("示例2：追加共享列表")
    with 创建管理器() as 管理器:
        名单 = 管理器.list()
        名单.extend(["甲", "乙"])
        print(list(名单))

    print("示例3：空结果可先复制再关闭管理器")
    with 创建管理器() as 管理器:
        快照 = dict(管理器.dict())
    print(快照)

    print("示例4：手动管理生命周期")
    管理器 = 创建管理器()
    try:
        print("任务数", len(管理器.list(["日报"])))
    finally:
        管理器.shutdown()

    print("示例5：无法识别的启动方式")
    try:
        创建管理器(启动方式="未知")
    except ValueError as 错误:
        print(错误)

    print("示例6：从多个工作进程汇总报表状态")
    上下文 = multiprocessing.get_context("spawn")
    with 创建管理器(启动方式="spawn") as 管理器:
        状态 = 管理器.dict()
        作业列表 = [上下文.Process(target=状态.update, args=({名称: "完成"},)) for 名称 in ("日报", "周报")]
        for 作业 in 作业列表:
            作业.start()
        for 作业 in 作业列表:
            作业.join()
        报告 = dict(状态)
    print("已完成报表", sorted(报告))
