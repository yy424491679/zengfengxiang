import multiprocessing


def 多进程_队列_创建(最大容量=0):
    """功能说明:
        创建并返回一个新的多进程队列对象。

    参数：
        - 最大容量（int）: 队列的最大容量。默认为0，表示无限容量。

    返回：
        - 多进程队列对象，如果创建成功
        - None，如果创建失败
    """
    try:
        queue = multiprocessing.Queue(maxsize=int(最大容量))
        return queue
    except Exception:
        return None


if __name__ == "__main__":
    from queue import Queue
    from unittest.mock import patch

    # 演示容量与入队规则，使用内存队列避免启动后台馈送线程。
    with patch.object(multiprocessing, "Queue", side_effect=Queue):
        print("示例1：默认容量不设上限")
        print(多进程_队列_创建().maxsize)

        print("示例2：只准排一项")
        print(多进程_队列_创建(1).maxsize)

        print("示例3：传入数字字符串")
        print(多进程_队列_创建("3").maxsize)

        print("示例4：零表示不设上限")
        print(多进程_队列_创建(0).maxsize)

        print("示例5：无效容量")
        print(多进程_队列_创建("未知"))

        print("示例6：应用场景：给待处理日报留两个位置")
        日报 = 多进程_队列_创建(2)
        日报.put("早班")
        日报.put("晚班")
        print(日报.full(), 日报.get_nowait())
