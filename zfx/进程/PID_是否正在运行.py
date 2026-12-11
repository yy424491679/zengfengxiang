import psutil


def PID_是否正在运行(pid: int | str) -> bool:
    """判断指定 PID 对应的进程当前是否正在运行。

    功能说明:
        - 进程存在且 is_running() 为 True 时返回 True。
        - 参数无效、进程不存在或发生异常时返回 False。

    Args:
        pid (int | str): 要判断的进程 PID。

    Returns:
        bool: 进程正在运行返回 True；否则返回 False。
    """
    try:
        pid = int(pid)
        return psutil.Process(pid).is_running()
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
    进程.is_running.return_value = True
    with patch.object(psutil, "Process", return_value=进程) as 查询:
        print("示例1：使用数字 PID")
        print(PID_是否正在运行(125))

        print("示例2：使用字符串 PID")
        print(PID_是否正在运行("125"))

        print("示例3：空字符串不是 PID")
        print(PID_是否正在运行(""))

        print("示例4：进程已经退出")
        查询.side_effect = psutil.NoSuchProcess(125)
        print(PID_是否正在运行(125))

        print("示例5：模拟权限不足")
        查询.side_effect = psutil.AccessDenied(125)
        print(PID_是否正在运行(125))

        print("示例6：应用场景：按任务名保存批处理结果")
        查询.side_effect = None
        结果 = {"日报": PID_是否正在运行(125), "无效编号": PID_是否正在运行("未知")}
        print(结果)
