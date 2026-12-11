def 获取最新十封邮件(服务器对象):
    """从已连接的 POP3 服务器中获取最新的十封邮件，以列表形式返回。

    功能说明:
        从已连接的 POP3 服务器中获取最新的十封邮件，以列表形式返回。

    Args:
        服务器对象 (poplib.POP3): 已连接并登录的 POP3 服务器对象。

    Returns:
        list[bytes] | Literal[False]: 最近至多十封邮件的原始字节列表；邮箱为空或获取失败时返回 False。

    Notes:
        - 此函数最多返回最新的十封邮件，如果邮箱中邮件少于十封，则返回全部邮件。
        - 返回的是原始邮件内容（字节序列），可以使用 email 模块对其进行解析和处理。

    Examples:
        from zfx import 邮件POP3 as zfx_pop3

        邮件服务器 = zfx_pop3.登录('pop.服务器.com', '用户名', '密码')
        最新邮件列表 = zfx_pop3.获取最新十封邮件(邮件服务器)
        if 最新邮件列表:
            for idx, 邮件内容 in enumerate(最新邮件列表, 1):
                print(f"第 {idx} 封邮件内容: {邮件内容}")
        else:
            print("获取邮件失败或邮箱中无邮件")
    """
    try:
        # 获取邮箱中的邮件数量和总大小
        邮件数量, _ = 服务器对象.stat()

        if 邮件数量 == 0:
            return False  # 如果邮箱中没有邮件，返回 False

        # 确定要获取的邮件数量（最多获取十封）
        获取邮件数量 = min(10, 邮件数量)

        # 初始化存储邮件内容的列表
        邮件列表 = []

        # 从最新开始获取邮件，编号从1开始，获取最新的十封邮件
        for i in range(邮件数量, 邮件数量 - 获取邮件数量, -1):
            响应状态, 邮件内容, _ = 服务器对象.retr(i)
            邮件完整内容 = b'\r\n'.join(邮件内容)
            邮件列表.append(邮件完整内容)

        return 邮件列表  # 返回最新十封邮件的字节序列列表
    except Exception:
        return False  # 捕获异常并返回 False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 这里构造 POP3 服务器答复，不连接真实邮箱。
    邮箱 = Mock()
    邮箱.retr.side_effect = lambda 编号: (b"+OK", [f"Subject: mail-{编号}".encode(), b"", b"body"], 0)

    # 示例1：读取当前邮箱的一封邮件
    邮箱.stat.return_value = (1, 1 * 40)
    print(获取最新十封邮件(邮箱))

    # 示例2：有多封邮件时确定编号和顺序
    邮箱.stat.return_value = (4, 4 * 40)
    print(获取最新十封邮件(邮箱))

    # 示例3：邮箱中没有邮件
    邮箱.stat.return_value = (0, 0 * 40)
    print(获取最新十封邮件(邮箱))

    # 示例4：邮件只有一行
    邮箱.stat.return_value = (1, 1 * 40)
    邮箱.retr.side_effect = None
    邮箱.retr.return_value = (b"+OK", [b"Subject: hello"], 0)
    print(获取最新十封邮件(邮箱))

    # 示例5：读取过程中断
    邮箱.stat.return_value = (2, 2 * 40)
    邮箱.retr.side_effect = OSError("连接中断")
    print(获取最新十封邮件(邮箱))

    # 示例6：从原文整理邮件主题清单
    from email.parser import BytesParser
    邮箱.stat.return_value = (3, 3 * 40)
    邮箱.retr.side_effect = lambda 编号: (b"+OK", [f"Subject: mail-{编号}".encode(), b"", b"body"], 0)
    结果 = 获取最新十封邮件(邮箱)
    for 原文 in 结果 or []:
        print(BytesParser().parsebytes(原文)["Subject"])
