def 多进程_进程对象_终止进程(进程对象):
    """功能说明:
        终止一个运行中的进程。

    参数：
        - 进程对象：需要终止的进程对象

    返回：
        - True 如果成功终止进程
        - False 如果终止进程失败或进程对象无效
    """
    try:
        if 进程对象.is_alive():
            进程对象.terminate()
            进程对象.join()  # 等待子进程正确终止
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟进程对象，不会启动或停止本机进程。
    任务 = Mock(pid=120, exitcode=None)
    任务.is_alive.return_value = True
    print("示例1：读取当前作业")
    print(多进程_进程对象_终止进程(任务))

    print("示例2：切换到已结束的作业")
    任务.is_alive.return_value = False
    print(多进程_进程对象_终止进程(任务))

    print("示例3：作业尚未启动")
    待启动 = Mock(pid=None, exitcode=None)
    待启动.is_alive.return_value = False
    print(多进程_进程对象_终止进程(待启动))

    print("示例4：没有进程对象")
    print(多进程_进程对象_终止进程(None))

    print("示例5：作业以失败状态退出")
    失败 = Mock(pid=130, exitcode=1)
    失败.is_alive.return_value = False
    print(多进程_进程对象_终止进程(失败))

    print("示例6：应用场景：按作业编号保存处理结果")
    报告 = {名称: 多进程_进程对象_终止进程(对象) for 名称, 对象 in [("日报", 任务), ("月报", 失败)]}
    print(报告)
