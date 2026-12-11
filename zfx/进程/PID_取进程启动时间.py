from datetime import datetime
import psutil


def PID_取进程启动时间(pid: int | str) -> str:
    """根据进程 PID 获取进程启动时间。

    功能说明:
        - 返回时间格式固定为 "YYYY-MM-DD HH:MM:SS"。
        - 当 PID 不存在、无权限访问、参数无效或发生异常时，返回空字符串。

    Args:
        pid (int | str): 要查询的进程 PID。

    Returns:
        str: 成功返回进程启动时间；失败返回空字符串。
    """
    try:
        pid = int(pid)
        时间戳 = psutil.Process(pid).create_time()
        return datetime.fromtimestamp(时间戳).strftime('%Y-%m-%d %H:%M:%S')
    except Exception:
        return ''


if __name__ == "__main__":
    from types import SimpleNamespace
    from unittest.mock import Mock, patch

    # 使用模拟的报告进程，示例中的 PID 只用于演示。
    进程 = Mock(pid=125, info={"pid": 125, "name": "report.exe", "exe": "C:/演示/report.exe"})
    进程.name.return_value = "report.exe"
    进程.exe.return_value = "C:/演示/report.exe"
    进程.create_time.return_value = 1735689600
    进程.create_time.return_value = 1735689600
    with patch.object(psutil, "Process", return_value=进程) as 查询:
        print("示例1：使用数字 PID")
        print(PID_取进程启动时间(125))

        print("示例2：使用字符串 PID")
        print(PID_取进程启动时间("125"))

        print("示例3：空字符串不是 PID")
        print(PID_取进程启动时间(""))

        print("示例4：进程已经退出")
        查询.side_effect = psutil.NoSuchProcess(125)
        print(PID_取进程启动时间(125))

        print("示例5：模拟权限不足")
        查询.side_effect = psutil.AccessDenied(125)
        print(PID_取进程启动时间(125))

        print("示例6：应用场景：按任务名保存批处理结果")
        查询.side_effect = None
        结果 = {"日报": PID_取进程启动时间(125), "无效编号": PID_取进程启动时间("未知")}
        print(结果)
