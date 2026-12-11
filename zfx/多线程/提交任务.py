"""提交线程池或进程池任务。"""

from __future__ import annotations

from concurrent.futures import Executor, Future
from typing import Callable, ParamSpec, TypeVar

_参数 = ParamSpec("_参数")
_结果 = TypeVar("_结果")


def 提交任务(执行器: Executor, 目标函数: Callable[_参数, _结果], /,
         *参数: _参数.args, **关键字参数: _参数.kwargs) -> Future[_结果]:
    """将一次函数调用交给已有的线程池或进程池执行，返回代表这次调用的 Future。

    功能说明:
        将一次函数调用交给已有的线程池或进程池执行，返回代表这次调用的 Future。

    Args:
        执行器 (Executor): 已创建的线程池或进程池，负责调度这次任务。
        目标函数 (Callable[_参数, _结果]): 每次任务实际调用的函数或其他可调用对象。
        *参数 (Any): 传给目标函数的位置参数，保持调用时的顺序。
        **关键字参数 (Any): 按名称传给目标函数的参数。

    Returns:
        Future[_结果]: 原生 Future 对象。用其 result() 或中文的 取任务结果 读取返回值或任务异常。
        执行器由创建者管理；执行器关闭后再次提交会抛出 RuntimeError。

    Notes:
        执行器、目标函数：依次作为前两个位置参数传入。
        后续参数：按原样传给目标函数；目标函数可以有名为“执行器”或“目标函数”的关键字参数。
        使用进程池时，目标函数、参数和返回值需要能够在进程间传输。
    """
    return 执行器.submit(目标函数, *参数, **关键字参数)


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor

    with ThreadPoolExecutor(max_workers=2) as 池:
        print("示例1：提交一个位置参数并取得结果")
        print(提交任务(池, abs, -7).result())

        print("示例2：目标函数可以没有参数")
        print(提交任务(池, list).result())

        print("示例3：传入目标函数自己的关键字参数")
        print(提交任务(池, sorted, [2, 4, 1], reverse=True).result())

        print("示例4：同名关键字属于目标函数")
        print(提交任务(池, dict, 执行器="一号设备", 目标函数="校验").result())

        print("示例5：读取失败任务的原始异常")
        错误任务 = 提交任务(池, int, "没有数字")
        try:
            错误任务.result()
        except ValueError as 错误:
            print("转换失败", 错误)

        print("示例6：应用场景，将各份订单的行金额并发汇总")
        订单 = {"A01": [12, 8], "B02": [5, 7, 9], "C03": []}
        对账任务 = {编号: 提交任务(池, sum, 金额) for 编号, 金额 in 订单.items()}
        for 编号, 任务 in 对账任务.items():
            print("订单", 编号, "合计", 任务.result())
