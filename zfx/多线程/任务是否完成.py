"""检查一个 Future 是否已经结束。"""

from concurrent.futures import Future


def 任务是否完成(任务: Future) -> bool:
    """立即查看任务是否已结束。

    功能说明:
        正常返回、执行失败和取消都算结束。

    Args:
        任务 (Future): 要检查的原生 Future。

    Returns:
        bool: 结束返回 True；排队中或运行中返回 False。需要结果时可调用 取任务结果。
        检查只反映此刻的状态，任务可在下一刻结束。
    """
    return 任务.done()


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor

    print("示例1：刚创建的任务")
    任务 = Future()
    print(任务是否完成(任务))

    print("示例2：正在运行的任务")
    任务.set_running_or_notify_cancel()  # 这里手动演示执行器启动任务后的状态
    print(任务是否完成(任务))

    print("示例3：成功结束")
    任务.set_result("完成")
    print(任务是否完成(任务), 任务.result())

    print("示例4：取消也算结束")
    已取消 = Future()
    已取消.cancel()
    print(任务是否完成(已取消), 已取消.cancelled())

    print("示例5：失败任务的结束状态")
    失败任务 = Future()
    失败任务.set_exception(ValueError("缺少数量"))
    print(任务是否完成(失败任务), "错误信息", 失败任务.exception())

    print("示例6：应用场景，为批处理任务生成执行情况摘要")
    with ThreadPoolExecutor(max_workers=2) as 池:
        任务表 = {文本: 池.submit(int, 文本) for 文本 in ["12", "待核对", "7"]}
    for 文本, 任务 in 任务表.items():
        if 任务是否完成(任务):
            print(文本, "已完成" if 任务.exception() is None else "需要核对")
