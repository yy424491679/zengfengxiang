import psutil


def PID_取CPU占用(pid: int | str, 间隔秒数: float = 0.0) -> float:
    """根据进程 PID 获取 CPU 占用率。

    功能说明:
        - 返回值为百分比数值，例如 12.5 表示 12.5%。
        - 传正数会在这段时间内采样，例如 0.2 表示等待约 0.2 秒。
        - 每次调用均新建进程对象，默认间隔 0.0 通常只能得到首次采样的 0.0。
        - 参数无效、进程不存在、无权限访问或发生异常时返回 0.0。

    Args:
        pid (int | str): 要查询的进程 PID。
        间隔秒数 (float): CPU 占用率采样间隔秒数，默认为 0.0。

    Returns:
        float: 成功返回 CPU 占用百分比。0.0 也可能来自未完成首次采样或查询失败。
    """
    try:
        pid = int(pid)
        间隔秒数 = float(间隔秒数)
        return float(psutil.Process(pid).cpu_percent(interval=间隔秒数))
    except Exception:
        return 0.0


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    # 用模拟进程给出固定采样结果，不依赖运行机器当时的负载。
    进程 = Mock()
    with patch.object(psutil, "Process", return_value=进程) as 查询:
        print("示例1：采样 0.2 秒得到 CPU 占用率")
        进程.cpu_percent.return_value = 12.5
        print(PID_取CPU占用(125, 间隔秒数=0.2), "%")

        print("示例2：默认间隔通常返回首次采样的零值")
        进程.cpu_percent.return_value = 0.0
        print(PID_取CPU占用("125"))

        print("示例3：空字符串不是 PID")
        print(PID_取CPU占用(""))

        print("示例4：进程已经退出")
        查询.side_effect = psutil.NoSuchProcess(125)
        print(PID_取CPU占用(125, 0.2))

        print("示例5：模拟权限不足")
        查询.side_effect = psutil.AccessDenied(125)
        print(PID_取CPU占用(125, 0.2))

        print("示例6：找出占用超过 80% 的后台任务")
        查询.side_effect = None
        进程.cpu_percent.side_effect = [12.5, 87.0]
        for 名称, 编号 in [("日报", 125), ("导出", 206)]:
            占用 = PID_取CPU占用(编号, 间隔秒数=0.2)
            if 占用 >= 80:
                print(f"{名称}（PID {编号}）占用 {占用:.1f}%，请复查。")
