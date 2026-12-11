from contextlib import closing

if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.多进程"

from ..多线程.逐项获取执行结果 import 逐项获取执行结果 as _逐项获取执行结果
from .创建进程池 import 创建进程池 as _创建进程池


def 限并发执行任务(目标函数, 参数序列, 最大并发数=4, *, 启动方式=None):
    """在多个进程中执行同一函数，按输入顺序返回结果。

    功能说明:
        任务完成才补充新任务，
        尚未收回结果的任务数始终不超过最大并发数。

    Args:
        目标函数 (Callable): 能被子进程导入的函数。使用 Windows 时请把进程启动代码放在主入口内。
        参数序列 (Iterable): 可迭代的任务参数。元组会展开成多个位置参数，其他元素作为一个参数。
        最大并发数 (int): 正整数，默认 4。可传入生成器，按需要消耗输入。
        启动方式 (str | None): 默认采用平台设置，可以指定 "spawn"。

    Returns:
        list[object]: 返回列表，空输入返回 []。输入迭代或任务执行出错时抛出原异常，不返回部分结果。此时停止读取新任务，撤销还可以取消的任务，等待已开始的任务结束并释放进程池。结果列表仍占用与已完成任务数成正比的内存。
    """
    if not callable(目标函数):
        raise TypeError("目标函数必须可调用")
    if isinstance(最大并发数, bool) or not isinstance(最大并发数, int) or 最大并发数 < 1:
        raise ValueError("最大并发数必须是大于零的整数")

    结果 = []
    池 = _创建进程池(最大并发数, 启动方式=启动方式)
    try:
        with closing(_逐项获取执行结果(池, 目标函数, 参数序列, 最大在途数=最大并发数)) as 结果流:
            for 项 in 结果流:
                if not 项["成功"]:
                    raise 项["异常"]
                序号 = 项["序号"]
                if 序号 >= len(结果):
                    结果.extend([None] * (序号 + 1 - len(结果)))
                结果[序号] = 项["结果"]
        return 结果
    finally:
        池.shutdown(wait=True, cancel_futures=True)


if __name__ == "__main__":
    from multiprocessing import freeze_support
    freeze_support()

    print("示例1：逐个处理单参数任务")
    print(限并发执行任务(abs, [-3, 5, -1], 2))

    print("示例2：用元组提供多个参数")
    print(限并发执行任务(pow, [(2, 3), (3, 2)], 2, 启动方式="spawn"))

    print("示例3：传入空序列")
    print(限并发执行任务(len, [], 1))

    print("示例4：拒绝无效并发数")
    try:
        限并发执行任务(sum, [], 0)
    except ValueError as 错误:
        print(错误)

    print("示例5：在调用处处理子进程异常")
    try:
        限并发执行任务(int, ["12", "未知"], 1)
    except ValueError:
        print("部分输入不是数字，本批未生成结果")

    print("示例6：逐批统计订单金额，并按原来的班次汇总")
    班次 = {"早班": [12, 18], "中班": [7], "晚班": [5, 15, 20]}
    金额 = 限并发执行任务(sum, (账目 for 账目 in 班次.values()), 2, 启动方式="spawn")
    print(dict(zip(班次, 金额)))
