"""等待一组 Future，并按当前状态分成已完成和未完成两组。"""

from __future__ import annotations

from collections.abc import Iterable
from concurrent.futures import ALL_COMPLETED, FIRST_COMPLETED, FIRST_EXCEPTION, Future, TimeoutError
from typing import TypeVar

if __package__:
    from .按完成顺序取任务 import 按完成顺序取任务 as _按完成顺序取任务
else:
    # 示例也可从任意目录直接按文件路径运行。
    from pathlib import Path
    from runpy import run_path

    _按完成顺序取任务 = run_path(str(Path(__file__).with_name("按完成顺序取任务.py")))["按完成顺序取任务"]

_结果 = TypeVar("_结果")


def 等待一组任务(任务集合: Iterable[Future[_结果]], 超时秒数: float | None = None,
          等待条件: str = "全部完成") -> tuple[set[Future[_结果]], set[Future[_结果]]]:
    """按条件等待线程池或进程池的一组任务，然后分开返回已经结束的任务和尚未结束的任务。

    功能说明:
        按条件等待线程池或进程池的一组任务，然后分开返回已经结束的任务和尚未结束的任务。

    Args:
        任务集合 (Iterable[Future[_结果]]): 可迭代的 Future，重复项目只计一次。
        超时秒数 (float | None): 默认 None 表示一直等；0 表示只查看当前状态。
        等待条件 (str): “全部完成”（默认）、“任一完成”或“首次异常”。“首次异常”在某个
            目标函数失败时返回；若没有目标函数失败，则等到全部结束。取消不算目标函数失败。
            同样支持 concurrent.futures 中对应的三个英文常量。

    Returns:
        tuple[set[Future[_结果]], set[Future[_结果]]]: (已完成集合, 未完成集合)。超时也会返回这两个集合。已完成包括成功、失败和取消；
        集合为观察时的快照，未完成的任务继续执行。调用 Future.result() 时才会收到任务异常。
        条件名称无效时抛出 ValueError。
    """
    if 等待条件 not in ("全部完成", "任一完成", "首次异常",
                    ALL_COMPLETED, FIRST_COMPLETED, FIRST_EXCEPTION):
        raise ValueError("等待条件应为“全部完成”、“任一完成”或“首次异常”")

    全部任务 = set(任务集合)
    完成通知 = _按完成顺序取任务(全部任务, 超时秒数)
    try:
        for 任务 in 完成通知:
            if 等待条件 in ("任一完成", FIRST_COMPLETED):
                break
            if 等待条件 in ("首次异常", FIRST_EXCEPTION):
                if not 任务.cancelled() and 任务.exception() is not None:
                    break
    except TimeoutError:
        pass  # 达到等待上限后，仍然给调用者返回两组任务。
    finally:
        完成通知.close()

    已完成 = {任务 for 任务 in 全部任务 if 任务.done()}
    return 已完成, 全部任务 - 已完成


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event

    print("示例1：等待两个已经有结果的任务")
    第一项, 第二项 = Future(), Future()
    第一项.set_result("甲")
    第二项.set_result("乙")
    已完成, 未完成 = 等待一组任务([第一项, 第二项])
    print("已完成", len(已完成), "待处理", len(未完成))

    print("示例2：空集合立即返回")
    print(等待一组任务([]))

    print("示例3：零秒检查，保留仍在等待的任务")
    尚未开始 = Future()
    已完成, 未完成 = 等待一组任务([第一项, 尚未开始], 超时秒数=0)
    print("已完成", len(已完成), "待处理", len(未完成))

    print("示例4：任一任务结束即可继续")
    已完成, 未完成 = 等待一组任务([第二项, 尚未开始], 等待条件="任一完成")
    print("首批结果", [项.result() for 项 in 已完成])

    print("示例5：遇到失败任务即可返回并查看原因")
    失败任务 = Future()
    失败任务.set_exception(ValueError("订单缺少金额"))
    已完成, 未完成 = 等待一组任务([失败任务, 尚未开始], 等待条件="首次异常")
    print("失败原因", 失败任务.exception(), "尚未完成", len(未完成))

    print("示例6：应用场景，先显示可用的日报，再等待延迟报表")
    放行 = Event()
    with ThreadPoolExecutor(max_workers=2) as 池:
        慢表 = 池.submit(放行.wait)
        快表 = 池.submit(sum, [4, 6, 7])
        try:
            已完成, 未完成 = 等待一组任务([快表, 慢表], 等待条件="任一完成")
            print("日报小计", 快表.result(), "待补报表", len(未完成))
        finally:
            放行.set()
        已完成, 未完成 = 等待一组任务([快表, 慢表])
        print("报表齐全", len(已完成), "剩余", len(未完成))
