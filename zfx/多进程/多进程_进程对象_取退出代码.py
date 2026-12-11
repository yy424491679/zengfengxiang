def 多进程_进程对象_取退出代码(进程对象):
    """功能说明:
        返回进程对象的退出代码。

    参数：
        - 进程对象：需要获取退出代码的进程对象

    返回：
        - 进程对象的退出代码，如果获取成功
        - None，如果获取失败
    """
    try:
        return 进程对象.exitcode
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟进程对象，不会启动或停止本机进程。
    任务 = Mock(pid=120, exitcode=None)
    任务.is_alive.return_value = True
    print("示例1：读取当前作业")
    print(多进程_进程对象_取退出代码(任务))

    print("示例2：切换到已结束的作业")
    任务.exitcode = 0
    print(多进程_进程对象_取退出代码(任务))

    print("示例3：作业尚未启动")
    待启动 = Mock(pid=None, exitcode=None)
    待启动.is_alive.return_value = False
    print(多进程_进程对象_取退出代码(待启动))

    print("示例4：没有进程对象")
    print(多进程_进程对象_取退出代码(None))

    print("示例5：作业以失败状态退出")
    失败 = Mock(pid=130, exitcode=1)
    失败.is_alive.return_value = False
    print(多进程_进程对象_取退出代码(失败))

    print("示例6：应用场景：按作业编号保存处理结果")
    报告 = {名称: 多进程_进程对象_取退出代码(对象) for 名称, 对象 in [("日报", 任务), ("月报", 失败)]}
    print(报告)
