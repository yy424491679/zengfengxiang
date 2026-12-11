import multiprocessing
from concurrent.futures import ProcessPoolExecutor


def 创建进程池(最大工作数=None, *, 启动方式=None, 初始化函数=None, 初始化参数=()):
    """创建一组可以重复接收任务的工作进程。

    功能说明:
        用 with 管理进程池，退出时会等待任务结束。

    Args:
        最大工作数 (int | None): 同时运行的工作进程上限。默认交给 Python 根据系统环境选择。
        启动方式 (str | None): 默认使用当前平台的方式。用 "spawn" 时，每个子进程都会重新导入主模块。
        初始化函数 (Callable | None): 可选的模块级函数，在每个工作进程接到第一个任务前调用一次。
        初始化参数 (tuple | list): 传给初始化函数的位置参数，可以是元组或列表。无参数时用空元组。

    Returns:
        concurrent.futures.ProcessPoolExecutor: 返回 ProcessPoolExecutor，可调用 submit、map 和 shutdown。无效的工作数、启动方式或初始化函数会抛出异常。

    Notes:
        创建池、提交任务的代码放在主入口保护内。子进程函数、参数及结果须能序列化，
        例如内置函数或者独立模块的顶层函数。初始化失败会使该池无法继续接收任务。
    """
    if 最大工作数 is not None and (
        isinstance(最大工作数, bool) or not isinstance(最大工作数, int) or 最大工作数 < 1
    ):
        raise ValueError("最大工作数必须是正整数或 None")
    if not isinstance(初始化参数, (list, tuple)):
        raise TypeError("初始化参数必须是元组或列表")
    return ProcessPoolExecutor(
        max_workers=最大工作数,
        mp_context=multiprocessing.get_context(启动方式),
        initializer=初始化函数,
        initargs=tuple(初始化参数),
    )


if __name__ == "__main__":
    multiprocessing.freeze_support()

    print("示例1：把一个计算交给工作进程")
    with 创建进程池(1) as 进程池:
        print(进程池.submit(pow, 2, 10).result())

    print("示例2：使用 spawn 依次返回三项结果")
    with 创建进程池(2, 启动方式="spawn") as 进程池:
        print(list(进程池.map(abs, [-4, 0, -8])))

    print("示例3：空任务列表")
    with 创建进程池(1) as 进程池:
        print(list(进程池.map(len, [])))

    print("示例4：工作数不能为零")
    try:
        创建进程池(0)
    except ValueError as 错误:
        print(错误)

    print("示例5：工作进程报告任务异常")
    with 创建进程池(1) as 进程池:
        try:
            进程池.submit(int, "待填写").result()
        except ValueError:
            print("输入无法转换成整数")

    print("示例6：并行统计各份报表的行数")
    报表 = {"日报": ["甲", "乙"], "周报": ["丙"], "空表": []}
    with 创建进程池(2, 启动方式="spawn") as 进程池:
        行数 = 进程池.map(len, 报表.values())
        print(dict(zip(报表, 行数)))
