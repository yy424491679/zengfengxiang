import psutil


def PID_取子进程ID列表(pid: int | str, 是否递归: bool = False) -> list[int]:
    """根据进程 PID 获取子进程 PID 列表。

    功能说明:
        - 默认仅返回直接子进程 PID。
        - 当“是否递归”为 True 时，会返回全部层级的子进程 PID。
        - 参数无效、进程不存在、无权限访问或发生异常时返回空列表。

    Args:
        pid (int | str): 要查询的进程 PID。
        是否递归 (bool): 是否递归获取全部子进程，默认为 False。

    Returns:
        list[int]: 成功返回子进程 PID 列表；失败返回空列表。
    """
    try:
        pid = int(pid)
        return [int(进程对象.pid) for 进程对象 in psutil.Process(pid).children(recursive=是否递归)]
    except Exception:
        return []


if __name__ == "__main__":
    from types import SimpleNamespace
    from unittest.mock import Mock, patch

    # 使用模拟的报告进程，示例中的 PID 只用于演示。
    进程 = Mock(pid=125, info={"pid": 125, "name": "report.exe", "exe": "C:/演示/report.exe"})
    进程.name.return_value = "report.exe"
    进程.exe.return_value = "C:/演示/report.exe"
    进程.create_time.return_value = 1735689600
    进程.children.return_value = [SimpleNamespace(pid=126)]
    with patch.object(psutil, "Process", return_value=进程) as 查询:
        print("示例1：使用数字 PID")
        print(PID_取子进程ID列表(125))

        print("示例2：使用字符串 PID")
        print(PID_取子进程ID列表("125"))

        print("示例3：空字符串不是 PID")
        print(PID_取子进程ID列表(""))

        print("示例4：进程已经退出")
        查询.side_effect = psutil.NoSuchProcess(125)
        print(PID_取子进程ID列表(125))

        print("示例5：模拟权限不足")
        查询.side_effect = psutil.AccessDenied(125)
        print(PID_取子进程ID列表(125))

        print("示例6：应用场景：按任务名保存批处理结果")
        查询.side_effect = None
        结果 = {"日报": PID_取子进程ID列表(125), "无效编号": PID_取子进程ID列表("未知")}
        print(结果)
