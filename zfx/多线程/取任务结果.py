"""读取线程池或进程池任务的返回值。"""

from __future__ import annotations

from concurrent.futures import Future
from typing import TypeVar

_结果 = TypeVar("_结果")


def 取任务结果(任务: Future[_结果], 超时秒数: float | None = None) -> _结果:
    """等待一个 Future，并返回目标函数的原始结果。

    功能说明:
        已经结束的任务可以重复读取。

    Args:
        任务 (Future[_结果]): 执行器提交任务时返回的 Future。
        超时秒数 (float | None): 默认 None 表示一直等；0 表示立即检查。

    Returns:
        Any: 目标函数的原始返回值；取消、超时或任务自身的异常会向调用方抛出。

    Raises:
        TimeoutError: 等待到期抛出 TimeoutError，任务会继续执行。
        CancelledError: 已取消的任务抛出 CancelledError。

    Notes:
        等待到期抛出 TimeoutError，任务会继续执行。已取消的任务抛出 CancelledError；
        目标函数自身失败时抛出它的原始异常。
    """
    return 任务.result(timeout=超时秒数)


if __name__ == "__main__":
    from concurrent.futures import CancelledError, ThreadPoolExecutor, TimeoutError

    with ThreadPoolExecutor(max_workers=2) as 池:
        print("示例1：取得求和结果")
        print(取任务结果(池.submit(sum, [1, 2, 3])))

        print("示例2：成功任务也可以返回 None")
        print(取任务结果(池.submit(dict().get, "不存在")))

        print("示例3：在已完成任务上设零秒等待")
        已完成 = 池.submit(abs, -8)
        print(取任务结果(已完成), 取任务结果(已完成, 超时秒数=0))

        print("示例4：立即检查尚未完成的任务")
        待处理 = Future()
        try:
            取任务结果(待处理, 0)
        except TimeoutError:
            print("等待超时，可以稍后再读取")

        print("示例5：区分主动取消和任务自身的错误")
        已取消 = Future()
        已取消.cancel()
        for 任务 in (已取消, 池.submit(int, "无效")):
            try:
                取任务结果(任务)
            except CancelledError:
                print("已取消")
            except ValueError as 错误:
                print("数据错误", 错误)

        print("示例6：应用场景，汇总有效销量并标记无效数据")
        日销量 = {"一店": "20", "二店": "缺失", "三店": "15"}
        任务表 = {店名: 池.submit(int, 文本) for 店名, 文本 in 日销量.items()}
        合计 = 0
        for 店名, 任务 in 任务表.items():
            try:
                合计 += 取任务结果(任务)
            except ValueError:
                print(店名, "需要核对")
        print("有效销量合计", 合计)
