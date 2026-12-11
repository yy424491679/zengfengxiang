import psutil


def PID_是否存在(pid: int | str) -> bool:
    """判断指定 PID 对应的进程是否存在。

    功能说明:
        - 当 PID 对应的进程存在时返回 True。
        - 参数无效、进程不存在或发生异常时返回 False。

    Args:
        pid (int | str): 要判断的进程 PID。

    Returns:
        bool: 进程存在返回 True；否则返回 False。
    """
    try:
        pid = int(pid)
        return psutil.pid_exists(pid)
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import patch

    with patch.object(psutil, "pid_exists", return_value=True) as 查询:
        print("示例1：数字编号")
        print(PID_是否存在(125))

        print("示例2：字符串编号")
        print(PID_是否存在("125"))

        print("示例3：无效编号")
        print(PID_是否存在("未分配"))

        print("示例4：进程退出")
        查询.return_value = False
        print(PID_是否存在(125))

        print("示例5：模拟查询异常")
        查询.side_effect = OSError("模拟失败")
        print(PID_是否存在(125))

        print("示例6：应用场景：核查尚在运行的任务")
        查询.side_effect = [True, False]
        print({编号: PID_是否存在(编号) for 编号 in (125, 126)})
