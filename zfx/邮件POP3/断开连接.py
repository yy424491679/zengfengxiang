def 断开连接(服务器对象):
    """断开与邮件服务器的连接。

    功能说明:
        断开与邮件服务器的连接。

    Args:
        服务器对象 (poplib.POP3): 已连接的POP3服务器对象。

    Returns:
        bool: 如果断开成功，则返回True；否则返回False。
    """
    try:
        服务器对象.quit()
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 这里构造 POP3 服务器答复，不连接真实邮箱。
    邮箱 = Mock()

    # 示例1：发送会话命令
    print(断开连接(邮箱))

    # 示例2：查看服务器收到的操作
    邮箱.reset_mock()
    断开连接(邮箱)
    print(邮箱.quit.call_args_list)

    # 示例3：空连接对象
    print(断开连接(None))

    # 示例4：服务器拒绝命令
    邮箱.quit.side_effect = OSError("服务器拒绝")
    print(断开连接(邮箱))

    # 示例5：退出时掉线
    邮箱.quit.side_effect = TimeoutError()
    print(断开连接(邮箱))

    # 示例6：在模拟邮箱中记录处理结果
    邮箱.quit.side_effect = None
    收件统计 = {"已检查": 3, "成功退出": 断开连接(邮箱)}
    print(收件统计)
