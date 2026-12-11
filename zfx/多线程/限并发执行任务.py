from concurrent.futures import ThreadPoolExecutor, FIRST_COMPLETED, wait


def 限并发执行任务(目标函数, 参数序列, 最大并发数=4):
    """用固定数量的工作线程执行任务，并按输入顺序返回结果列表。

    参数：
        目标函数：每项任务需要调用的函数。
        参数序列：可迭代对象。元组会展开为位置参数，其他元素作为一个参数传入。
        最大并发数：同时运行的任务上限，默认 4，必须为大于零的整数。
    返回值：
        全部完成后返回结果列表。空输入返回 []。
    异常：
        参数不合法时抛出 TypeError 或 ValueError。任务失败时停止领取新任务，
        等待已提交的任务结束后向调用方抛出原异常。调用方可在目标函数中自行处理逐项失败。
    示例：
        >>> from zfx.多线程 import 限并发执行任务
        >>> 限并发执行任务(pow, [(2, 3), (3, 2)], 最大并发数=2)
        [8, 9]
    """
    if not callable(目标函数):
        raise TypeError("目标函数必须可调用")
    if isinstance(最大并发数, bool) or not isinstance(最大并发数, int) or 最大并发数 < 1:
        raise ValueError("最大并发数必须是大于零的整数")

    参数迭代器 = iter(参数序列)
    结果 = []
    待完成 = {}
    已取完 = False
    with ThreadPoolExecutor(max_workers=最大并发数) as 线程池:
        while 待完成 or not 已取完:
            while not 已取完 and len(待完成) < 最大并发数:
                try:
                    参数 = next(参数迭代器)
                except StopIteration:
                    已取完 = True
                    break
                参数组 = 参数 if isinstance(参数, tuple) else (参数,)
                待完成[线程池.submit(目标函数, *参数组)] = len(结果)
                结果.append(None)
            if 待完成:
                完成, _ = wait(待完成, return_when=FIRST_COMPLETED)
                for 任务 in 完成:
                    结果[待完成.pop(任务)] = 任务.result()
    return 结果
