import signal


def _屏蔽中断信号() -> None:
    """设置等待状态下的进程中断处理方式。

    功能说明:
        为当前进程设置中断信号处理方式；配合本库的等待状态使用。

    Returns:
        None: 完成可用信号的处理设置后返回。
    """
    try:
        signal.signal(signal.SIGINT, signal.SIG_IGN)
    except Exception:
        pass
    try:
        if hasattr(signal, "SIGBREAK"):
            signal.signal(signal.SIGBREAK, signal.SIG_IGN)
    except Exception:
        pass


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    # 模拟信号接口，保留当前程序的真实中断行为。
    with patch("__main__.signal", new=Mock(SIGINT=2, SIGBREAK=21)) as 信号:
        print("示例1：记录一次调用")
        _屏蔽中断信号()
        print(信号.signal.call_count)

        print("示例2：核对传入标志")
        _屏蔽中断信号()
        print(信号.signal.call_args)

        print("示例3：不支持额外信号")
        del 信号.SIGBREAK
        _屏蔽中断信号()
        print(信号.signal.call_args)

        print("示例4：模拟无权设置")
        信号.signal.side_effect = PermissionError()
        print(_屏蔽中断信号())

        print("示例5：模拟非主线程设置失败")
        信号.signal.side_effect = ValueError()
        print(_屏蔽中断信号())

        print("示例6：应用场景：核对模拟初始化流程")
        信号.signal.side_effect = None
        信号.signal.reset_mock()
        _屏蔽中断信号()
        print("初始化步骤数", 信号.signal.call_count)
