def 获取邮件内容(服务器对象, 邮件索引):
    """获取指定索引的邮件内容。

    功能说明:
        获取指定索引的邮件内容。

    Args:
        服务器对象 (poplib.POP3): 已经连接的 POP3 服务器对象。
        邮件索引 (int): 要获取的邮件的索引，索引从 1 开始。

    Returns:
        bytes | Literal[False]: 指定邮件的原始字节；邮件编号无效或服务器读取失败时返回 False。

    Notes:
        - 邮件索引从 1 开始，确保提供的索引值在合法范围内（不能小于 1，且不能大于邮箱中的邮件总数）。
        - 返回的是原始邮件内容的字节串，可以使用 email 模块进行解析和处理。

    Examples:
        from zfx import 邮件POP3 as zfx_pop3

        邮件服务器 = zfx_pop3.登录('pop.服务器.com', '用户名', '密码')
        邮件内容 = zfx_pop3.获取邮件内容(邮件服务器, 2)
        if 邮件内容:
            print(f"邮件内容: {邮件内容}")
        else:
            print("邮件获取失败或邮件不存在")
    """
    try:
        # 获取邮箱中的邮件列表
        _, 邮件列表, _ = 服务器对象.list()

        # 检查邮件索引是否合法
        if 邮件索引 > len(邮件列表) or 邮件索引 <= 0:
            return False  # 如果索引无效，返回 False

        # 获取指定索引的邮件内容
        _, 邮件内容, _ = 服务器对象.retr(邮件索引)

        # 将邮件内容组合为字节串
        邮件内容字节串 = b'\n'.join(邮件内容)
        return 邮件内容字节串
    except Exception:
        return False  # 如果发生异常，返回 False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 这里构造 POP3 服务器答复，不连接真实邮箱。
    邮箱 = Mock()
    邮箱.retr.side_effect = lambda 编号: (b"+OK", [f"Subject: mail-{编号}".encode(), b"", b"body"], 0)

    # 示例1：读取当前邮箱的一封邮件
    邮箱.list.return_value = (b"+OK", [f"{i} 40".encode() for i in range(1, 1+1)], 0)
    print(获取邮件内容(邮箱, 1))

    # 示例2：有多封邮件时确定编号和顺序
    邮箱.list.return_value = (b"+OK", [f"{i} 40".encode() for i in range(1, 4+1)], 0)
    print(获取邮件内容(邮箱, 2))

    # 示例3：邮箱中没有邮件
    邮箱.list.return_value = (b"+OK", [f"{i} 40".encode() for i in range(1, 0+1)], 0)
    print(获取邮件内容(邮箱, 1))

    # 示例4：指定不存在的编号
    邮箱.list.return_value = (b"+OK", [f"{i} 40".encode() for i in range(1, 1+1)], 0)
    print(获取邮件内容(邮箱, 99))

    # 示例5：读取过程中断
    邮箱.list.return_value = (b"+OK", [f"{i} 40".encode() for i in range(1, 2+1)], 0)
    邮箱.retr.side_effect = OSError("连接中断")
    print(获取邮件内容(邮箱, 2))

    # 示例6：从原文整理邮件主题清单
    from email.parser import BytesParser
    邮箱.list.return_value = (b"+OK", [f"{i} 40".encode() for i in range(1, 3+1)], 0)
    邮箱.retr.side_effect = lambda 编号: (b"+OK", [f"Subject: mail-{编号}".encode(), b"", b"body"], 0)
    结果 = 获取邮件内容(邮箱, 2)
    if 结果:
        print(BytesParser().parsebytes(结果)["Subject"])
