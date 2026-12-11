from concurrent.futures import CancelledError, Executor, Future
from queue import SimpleQueue
from typing import Any, Callable, Iterable, Iterator
from weakref import ref


def 逐项获取执行结果(
    执行器: Executor,
    目标函数: Callable[..., Any],
    参数序列: Iterable,
    *,
    最大在途数: int = 16,
) -> Iterator[dict]:
    """让线程池或进程池分批接收任务，哪个先报告完成，就先交给你处理。

    功能说明:
        某个任务出错时，会把异常放进这条记录，仍然可以继续处理其他任务。

    Args:
        执行器 (Executor): 已创建的线程池或进程池，负责调度这次任务。
        目标函数 (Callable[..., Any]): 每次任务实际调用的函数或其他可调用对象。
        参数序列 (Iterable): 逐项提供任务输入；每个元组展开为位置参数，其他值作为单个参数。
        最大在途数 (int): 已提交且尚未交付的任务上限，用于限制内存占用。

    Yields:
        dict: 每项含原输入序号、成功标志、结果和异常，按任务完成顺序交付。

    Notes:
        任务抛出的普通异常和任务取消会作为失败记录返回。参数、输入迭代器或提交
        出错时会直接抛出异常。提前停止读取时，使用 contextlib.closing 关闭迭代器；
        它会尝试取消仍在排队的任务，已经运行的任务由其目标函数和池负责结束。

        执行器是已创建的线程池或进程池，由调用方用 with 管理。
        参数序列支持列表和生成器。元组展开为多个位置参数，其他元素作为单个参数。
        最大在途数是已经提交、尚未交付给调用方的任务数量上限。默认 16，须为正整数。
        池的工作数决定最多几个任务同时运行，两项设置可以不同。

        返回惰性迭代器，从第一次迭代起才读取输入并提交任务。
        每条字典含“序号”（输入顺序，从 0 开始）、“成功”、“结果”和“异常”。
        正常返回 None 的任务仍标记为成功。多个任务同时完成时，交付顺序可能变化。
    """
    if isinstance(最大在途数, bool) or not isinstance(最大在途数, int):
        raise TypeError("最大在途数应为整数")
    if 最大在途数 < 1:
        raise ValueError("最大在途数必须大于零")
    if not callable(目标函数):
        raise TypeError("目标函数必须可调用")
    if not callable(getattr(执行器, "submit", None)):
        raise TypeError("执行器需要提供 submit 方法")

    输入 = enumerate(参数序列)
    已读完 = False
    待交付: dict[Future, int] = {}
    完成通知 = SimpleQueue()
    信箱引用 = ref(完成通知)

    def 报告完成(任务):
        # 执行器可在结果流关闭后继续运行，回调只在收件队列仍被使用时投递。
        信箱 = 信箱引用()
        if 信箱 is not None:
            信箱.put(任务)

    try:
        while True:
            while not 已读完 and len(待交付) < 最大在途数:
                try:
                    序号, 参数 = next(输入)
                except StopIteration:
                    已读完 = True
                    break
                参数组 = 参数 if isinstance(参数, tuple) else (参数,)
                任务 = 执行器.submit(目标函数, *参数组)
                待交付[任务] = 序号
                任务.add_done_callback(报告完成)

            if not 待交付:
                return
            完成任务 = 完成通知.get()
            序号 = 待交付.pop(完成任务)
            # 直接读取失败对象，避免把持有输入和其他任务的生成器帧写入业务异常栈。
            错误 = CancelledError() if 完成任务.cancelled() else 完成任务.exception()
            if 错误 is None:
                yield {"序号": 序号, "成功": True, "结果": 完成任务.result(), "异常": None}
            elif isinstance(错误, Exception):
                yield {"序号": 序号, "成功": False, "结果": None, "异常": 错误}
            else:
                raise 错误
    finally:
        for 任务 in 待交付:
            任务.cancel()


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    from contextlib import closing

    with ThreadPoolExecutor(max_workers=2) as 池:
        # 示例1：算出结果，并用序号找到原始输入
        for 记录 in 逐项获取执行结果(池, abs, [-8, -3]):
            print(记录["序号"], 记录["结果"])

        # 示例2：一个元组对应一次多参数调用
        print([行["结果"] for 行 in 逐项获取执行结果(池, pow, [(2, 3)])])

        # 示例3：空清单没有结果
        print(list(逐项获取执行结果(池, str, [])))

        # 示例4：一条坏数据不会盖住其他任务的结果
        for 行 in 逐项获取执行结果(池, int, ["12", "缺失", "8"]):
            print(行["结果"] if 行["成功"] else type(行["异常"]).__name__)

        # 示例5：找到第一项后，结束领取新任务
        with closing(逐项获取执行结果(池, abs, range(-100, 0), 最大在途数=2)) as 结果流:
            print("先完成的记录", next(结果流))

        # 示例6：应用场景，边读取订单金额边累计总额，记下需要人工复查的行号
        金额文本 = (值 for 值 in ["36", "待确认", "18", "7"])
        总金额, 待复查 = 0, []
        for 行 in 逐项获取执行结果(池, int, 金额文本, 最大在途数=2):
            if 行["成功"]:
                总金额 += 行["结果"]
            else:
                待复查.append(行["序号"] + 1)
        print("总金额", 总金额, "需复查的行", 待复查)
