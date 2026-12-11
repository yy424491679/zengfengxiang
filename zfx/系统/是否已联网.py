import socket


def 是否已联网():
    """判断当前电脑是否具备基础网络连通能力。

    功能说明:
        - 这个函数用于快速检测当前电脑是否能连上外部网络。
        - 它适合在执行网络请求、接口调用、自动化任务前先做一个简单的联网判断。
        - 如果连接测试失败，函数会返回 ``False``，不会把异常继续往外抛。

    Returns:
        bool: 已联网时返回 ``True``；未联网或检测失败时返回 ``False``。
    """
    try:
        with socket.create_connection(("1.1.1.1", 53), timeout=3):
            return True
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import MagicMock, patch

    with patch.object(socket, "create_connection", return_value=MagicMock()) as 连接:
        print("示例1：允许建立连接")
        连接.side_effect = None
        print(是否已联网())

        print("示例2：模拟超时")
        连接.side_effect = TimeoutError()
        print(是否已联网())

        print("示例3：对端拒绝")
        连接.side_effect = ConnectionRefusedError()
        print(是否已联网())

        print("示例4：本地不可达")
        连接.side_effect = OSError("不可达")
        print(是否已联网())

        print("示例5：网络恢复后重试")
        连接.side_effect = None
        print(是否已联网())

        print("示例6：应用场景：为同步任务选择状态")
        可用 = 是否已联网()
        print("可以开始同步" if 可用 else "保留任务等待重试")
