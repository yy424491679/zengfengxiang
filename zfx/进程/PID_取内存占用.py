import psutil


def PID_取内存占用(pid: int | str) -> int:
    """根据进程 PID 获取当前内存占用大小，单位为字节。

    功能说明:
        - 返回值为进程当前 RSS 内存占用。
        - 参数无效、进程不存在、无权限访问或发生异常时返回 0。

    Args:
        pid (int | str): 要查询的进程 PID。

    Returns:
        int: 成功返回内存占用字节数；失败返回 0。
    """
    try:
        pid = int(pid)
        return int(psutil.Process(pid).memory_info().rss)
    except Exception:
        return 0


if __name__ == "__main__":
    from types import SimpleNamespace
    from unittest.mock import Mock, patch

    # 使用模拟的报告进程，示例中的 PID 只用于演示。
    进程 = Mock(pid=125, info={"pid": 125, "name": "report.exe", "exe": "C:/演示/report.exe"})
    进程.name.return_value = "report.exe"
    进程.exe.return_value = "C:/演示/report.exe"
    进程.create_time.return_value = 1735689600
    进程.memory_info.return_value = SimpleNamespace(rss=4096)
    with patch.object(psutil, "Process", return_value=进程) as 查询:
        print("示例1：使用数字 PID")
        print(PID_取内存占用(125))

        print("示例2：使用字符串 PID")
        print(PID_取内存占用("125"))

        print("示例3：空字符串不是 PID")
        print(PID_取内存占用(""))

        print("示例4：进程已经退出")
        查询.side_effect = psutil.NoSuchProcess(125)
        print(PID_取内存占用(125))

        print("示例5：模拟权限不足")
        查询.side_effect = psutil.AccessDenied(125)
        print(PID_取内存占用(125))

        print("示例6：应用场景：按任务名保存批处理结果")
        查询.side_effect = None
        结果 = {"日报": PID_取内存占用(125), "无效编号": PID_取内存占用("未知")}
        print(结果)
