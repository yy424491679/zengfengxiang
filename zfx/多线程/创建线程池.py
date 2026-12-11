from concurrent.futures import ThreadPoolExecutor
from typing import Any, Callable


def 创建线程池(
    最大工作数: int | None = None,
    线程名前缀: str = "",
    *,
    初始化函数: Callable[..., Any] | None = None,
    初始化参数: tuple | list = (),
) -> ThreadPoolExecutor:
    """创建可反复接收任务的线程池。

    功能说明:
        最大工作数控制同一时间最多有几个工作线程执行任务。

    Args:
        最大工作数 (int | None): 正整数。默认 None，由当前 Python 版本选择线程数。
        线程名前缀 (str): 可在日志中辨认同一线程池的工作线程，默认由 Python 命名。
        初始化函数 (Callable[..., Any] | None): 可选。每个工作线程首次开始执行任务前，会各自调用一次。
        初始化参数 (tuple | list): 传给初始化函数的位置参数，用元组或列表表示。

    Returns:
        ThreadPoolExecutor: 返回标准库 ThreadPoolExecutor 对象。用 with 管理线程池，退出时会等待已提交任务完成并回收线程。
        submit 返回代表单项任务的 Future；可以调用它的 result 获取结果或捕获任务异常。

    Raises:
        TypeError: 参数类型错误会抛出 TypeError。
        ValueError: 工作数小于一、或单独提供初始化参数会抛出 ValueError。
    """
    if 最大工作数 is not None:
        if isinstance(最大工作数, bool) or not isinstance(最大工作数, int):
            raise TypeError("最大工作数应为整数或 None")
        if 最大工作数 < 1:
            raise ValueError("最大工作数必须大于零")
    if not isinstance(线程名前缀, str):
        raise TypeError("线程名前缀应为字符串")
    if 初始化函数 is not None and not callable(初始化函数):
        raise TypeError("初始化函数必须可调用")
    if not isinstance(初始化参数, (list, tuple)):
        raise TypeError("初始化参数应为元组或列表")
    if 初始化函数 is None and 初始化参数:
        raise ValueError("提供初始化参数时也需要提供初始化函数")
    return ThreadPoolExecutor(
        max_workers=最大工作数,
        thread_name_prefix=线程名前缀,
        initializer=初始化函数,
        initargs=tuple(初始化参数),
    )


if __name__ == "__main__":
    from threading import current_thread, local

    print("示例1：提交一个计算任务")
    with 创建线程池() as 池:
        print(池.submit(pow, 2, 3).result(timeout=3))

    print("示例2：一个工作线程依次处理任务")
    with 创建线程池(最大工作数=1) as 池:
        print(list(池.map(str.upper, ["am", "pm"], timeout=3)))

    print("示例3：用线程名前缀标记日志")
    with 创建线程池(1, "日报") as 池:
        print(池.submit(lambda: current_thread().name).result(timeout=3))

    print("示例4：工作数不能是零")
    try:
        创建线程池(0)
    except ValueError as 错误:
        print(错误)

    print("示例5：在等待结果时处理任务异常")
    with 创建线程池(1) as 池:
        try:
            池.submit(int, "未知").result(timeout=3)
        except ValueError as 错误:
            print("金额格式错误", 错误)

    print("示例6：应用场景：每个工作线程都使用同一批次名称")
    本地信息 = local()
    with 创建线程池(2, "报表", 初始化函数=setattr, 初始化参数=(本地信息, "批次", "六月")) as 池:
        def 生成记录(金额):
            return {"批次": 本地信息.批次, "金额": 金额}

        print(list(池.map(生成记录, [12, 18, 24], timeout=3)))
