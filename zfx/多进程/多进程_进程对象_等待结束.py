def 多进程_进程对象_等待结束(进程对象, 超时=None):
    """功能说明:
        等待进程对象结束。

    参数：
        - 进程对象：需要等待的进程对象
        - 超时：等待的最大时间（以秒为单位）。默认为None，表示无限等待。

    返回：
        - True 如果进程成功结束
        - False 如果等待失败或超时
    """
    try:
        进程对象.join(timeout=超时)
        if 进程对象.is_alive():
            return False
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟进程对象，不会启动或停止本机进程。
    任务 = Mock(pid=120, exitcode=None)
    任务.is_alive.return_value = True
    print("示例1：读取当前作业")
    print(多进程_进程对象_等待结束(任务))

    print("示例2：切换到已结束的作业")
    任务.is_alive.return_value = False
    print(多进程_进程对象_等待结束(任务))

    print("示例3：作业尚未启动")
    待启动 = Mock(pid=None, exitcode=None)
    待启动.is_alive.return_value = False
    print(多进程_进程对象_等待结束(待启动))

    print("示例4：没有进程对象")
    print(多进程_进程对象_等待结束(None))

    print("示例5：作业以失败状态退出")
    失败 = Mock(pid=130, exitcode=1)
    失败.is_alive.return_value = False
    print(多进程_进程对象_等待结束(失败))

    print("示例6：应用场景：按作业编号保存处理结果")
    报告 = {名称: 多进程_进程对象_等待结束(对象) for 名称, 对象 in [("日报", 任务), ("月报", 失败)]}
    print(报告)
