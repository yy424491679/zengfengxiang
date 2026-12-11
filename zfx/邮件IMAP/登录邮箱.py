def 登录邮箱(连接对象, 用户名, 密码):
    """使用IMAP连接对象进行邮箱登录。

    功能说明:
        使用IMAP连接对象进行邮箱登录。

    Args:
        连接对象 (imaplib.IMAP4): 使用 连接函数 返回的连接对象（IMAP4_SSL 或 IMAP4）。
        用户名 (str): 邮箱账户名。
        密码 (str): 邮箱密码。

    Returns:
        bool: 登录成功返回 True，失败返回 False。
    """
    try:
        连接对象.login(用户名, 密码)  # 使用 IMAP 连接对象进行登录
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 使用模拟邮箱展示服务器回复。
    邮箱 = Mock()
    邮箱.login.return_value = ("OK", [b"3"])

    # 示例1：完成正常会话操作
    print(登录邮箱(邮箱, "reader", "示例密码"))

    # 示例2：检查服务器收到的命令
    登录邮箱(邮箱, "guest", "演示")
    print(邮箱.login.call_args)

    # 示例3：没有连接对象
    print(登录邮箱(None, "reader", "示例密码"))

    # 示例4：服务器报告会话异常
    邮箱.login.side_effect = RuntimeError("服务器拒绝")
    print(登录邮箱(邮箱, "reader", "示例密码"))

    # 示例5：连接超时
    邮箱.login.side_effect = TimeoutError()
    print(登录邮箱(邮箱, "reader", "示例密码"))

    # 示例6：根据会话结果安排后续步骤
    邮箱.login.side_effect = None
    邮箱.login.return_value = ("OK", [b"3"])
    if 登录邮箱(邮箱, "reader", "示例密码"):
        邮箱.select("INBOX", readonly=True)
        print("已选中只读收件箱")
