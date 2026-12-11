import poplib


def 登录(服务器地址, 用户名, 密码):
    """尝试连接到指定的 POP3 服务器并登录邮箱账户（仅支持使用 110 端口的非加密协议）。

    功能说明:
        尝试连接到指定的 POP3 服务器并登录邮箱账户（仅支持使用 110 端口的非加密协议）。

    Args:
        服务器地址 (str): POP3 服务器的地址，例如 'pop.服务器.com'。
        用户名 (str): 邮箱账户的用户名。
        密码 (str): 邮箱账户的密码。

    Returns:
        poplib.POP3 | Literal[False]: 登录成功返回已通过身份验证的 POP3 连接，连接或认证失败时返回 False。

    Notes:
        - 此函数仅支持未加密的 POP3 协议（端口 110）。如果需要加密连接，请使用 POP3_SSL 或者其他安全协议。
        - 调用者应在完成所有操作后调用 `zfx_pop3.断开连接(邮件服务器)` 以关闭会话。

    Examples:
        from zfx import 邮件POP3 as zfx_pop3

        邮件服务器 = zfx_pop3.登录('pop.服务器.com', '用户名', '密码')
        if 邮件服务器:
            print("登录成功")
        else:
            print("登录失败")
    """
    try:
        # 连接到 POP3 服务器（110 端口，非加密）
        邮件服务器 = poplib.POP3(服务器地址, 110)

        # 尝试使用用户名和密码登录
        响应用户 = 邮件服务器.user(用户名)
        响应密码 = 邮件服务器.pass_(密码)

        # 判断是否成功登录
        if 响应用户.startswith(b'+OK') and 响应密码.startswith(b'+OK'):
            return 邮件服务器  # 返回成功连接的 POP3 服务器对象
        else:
            return False  # 登录失败
    except Exception:
        return False  # 捕获异常并返回 False


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    服务 = Mock()
    服务.user.return_value = b"+OK"
    服务.pass_.return_value = b"+OK"

    # 示例1：登录取得连接
    with patch("poplib.POP3", return_value=服务):
        print(登录("mail.example.org", "reader", "示例密码") is 服务)

    # 示例2：确认服务端口
    with patch("poplib.POP3", return_value=服务) as 建立连接:
        登录("mail.example.org", "reader", "示例密码")
        print(建立连接.call_args)

    # 示例3：用户被拒绝
    服务.user.return_value = b"-ERR"
    with patch("poplib.POP3", return_value=服务):
        print(登录("mail.example.org", "", "示例密码"))

    # 示例4：密码被拒绝
    服务.user.return_value = b"+OK"
    服务.pass_.return_value = b"-ERR"
    with patch("poplib.POP3", return_value=服务):
        print(登录("mail.example.org", "reader", ""))

    # 示例5：无法连接
    with patch("poplib.POP3", side_effect=ConnectionError()):
        print(登录("mail.example.org", "reader", "示例密码"))

    # 示例6：登录后统计邮件并退出
    服务.pass_.return_value = b"+OK"
    服务.stat.return_value = (4, 2000)
    with patch("poplib.POP3", return_value=服务):
        连接 = 登录("mail.example.org", "reader", "示例密码")
        if 连接:
            print("未删除的邮件数", 连接.stat()[0])
            连接.quit()
