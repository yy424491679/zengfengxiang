import psutil


def PID_终止进程(pid: int | str) -> bool:
    """根据进程 PID 终止指定进程。

    功能说明:
        - 会先调用 terminate()，再等待进程退出。
        - 当 PID 不存在、无权限访问、参数无效或发生异常时，返回 False。

    Args:
        pid (int | str): 要终止的进程 PID。

    Returns:
        bool: 终止成功返回 True；失败返回 False。
    """
    try:
        pid = int(pid)
        进程对象 = psutil.Process(pid)
        进程对象.terminate()
        try:
            进程对象.wait(timeout=3)
        except psutil.TimeoutExpired:
            return False
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from types import SimpleNamespace
    from unittest.mock import Mock, patch

    # 使用模拟的报告进程，示例中的 PID 只用于演示。
    进程 = Mock(pid=125, info={"pid": 125, "name": "report.exe", "exe": "C:/演示/report.exe"})
    进程.name.return_value = "report.exe"
    进程.exe.return_value = "C:/演示/report.exe"
    进程.create_time.return_value = 1735689600
    进程.wait.return_value = 0
    with patch.object(psutil, "Process", return_value=进程) as 查询:
        print("示例1：使用数字 PID")
        print(PID_终止进程(125))

        print("示例2：使用字符串 PID")
        print(PID_终止进程("125"))

        print("示例3：空字符串不是 PID")
        print(PID_终止进程(""))

        print("示例4：进程已经退出")
        查询.side_effect = psutil.NoSuchProcess(125)
        print(PID_终止进程(125))

        print("示例5：模拟权限不足")
        查询.side_effect = psutil.AccessDenied(125)
        print(PID_终止进程(125))

        print("示例6：应用场景：按任务名保存批处理结果")
        查询.side_effect = None
        结果 = {"日报": PID_终止进程(125), "无效编号": PID_终止进程("未知")}
        print(结果)
