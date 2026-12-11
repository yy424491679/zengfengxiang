import imaplib


def 连接服务器(服务器地址, 加密方式=True, 端口=None):
    """连接到IMAP服务器（支持加密和非加密连接）。

    功能说明:
        连接到IMAP服务器（支持加密和非加密连接）。

    Args:
        服务器地址 (str): IMAP服务器地址。
        加密方式 (bool): 是否使用加密连接（默认为True，表示使用SSL加密）。
        端口 (int, 可选): 自定义端口，若为None，则自动选择加密或非加密的标准端口。

    Returns:
        imaplib.IMAP4_SSL | imaplib.IMAP4 | None: 连接成功返回所选模式的对象，失败时返回 None。
    """
    try:
        if 加密方式:
            # 如果使用加密，默认端口为 993
            端口 = 端口 or 993
            邮箱 = imaplib.IMAP4_SSL(服务器地址, 端口)
        else:
            # 如果不使用加密，默认端口为 143
            端口 = 端口 or 143
            邮箱 = imaplib.IMAP4(服务器地址, 端口)
        return 邮箱
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    服务器 = "mail.example.org"
    会话 = Mock()

    # 示例1：使用默认加密连接
    with patch("imaplib.IMAP4_SSL", return_value=会话):
        print(连接服务器(服务器) is 会话)

    # 示例2：指定加密端口
    with patch("imaplib.IMAP4_SSL", return_value=会话) as 连接:
        连接服务器(服务器, 端口=1993)
        print(连接.call_args)

    # 示例3：选择普通连接
    with patch("imaplib.IMAP4", return_value=会话) as 连接:
        连接服务器(服务器, 加密方式=False)
        print(连接.call_args)

    # 示例4：服务不可达
    with patch("imaplib.IMAP4_SSL", side_effect=ConnectionError()):
        print(连接服务器(服务器))

    # 示例5：连接超时
    with patch("imaplib.IMAP4", side_effect=TimeoutError()):
        print(连接服务器(服务器, False, 1143))

    # 示例6：测试环境连通后读取收件箱状态
    with patch("imaplib.IMAP4_SSL", return_value=会话):
        邮箱 = 连接服务器(服务器)
        if 邮箱 is not None:
            邮箱.login("reader", "示例密码")
            邮箱.select.return_value = ("OK", [b"8"])
            print("邮件数", int(邮箱.select("INBOX", readonly=True)[1][0]))
            邮箱.logout()
