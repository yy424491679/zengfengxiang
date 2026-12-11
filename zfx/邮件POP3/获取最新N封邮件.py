def 获取最新N封邮件(服务器对象, 数量):
    """按当前 POP3 会话的邮件编号从大到小，读取最多指定数量的邮件原文。

    功能说明:
        按当前 POP3 会话的邮件编号从大到小，读取最多指定数量的邮件原文。

    Args:
        服务器对象 (poplib.POP3): 已登录的 POP3 或 POP3_SSL 连接。
        数量 (int): 需要读取的封数，传入正整数。超过可用邮件数时只返回现有邮件。

    Returns:
        list[bytes]: 返回字节串列表，每个元素是一封邮件的完整原文，各行以回车换行符连接。空邮箱、数量无效或取得编号列表失败时返回空列表。读取中断时返回已取到的邮件。

    Notes:
        顺序依据服务器提供的编号，与邮件正文中的发送时间无关。已标记删除的邮件
        不在本次读取范围内。连接由调用者管理。

    Examples:
        >>> from unittest.mock import Mock
        >>> 连接 = Mock()
        >>> 连接.list.return_value = (b"+OK", [b"1 12", b"4 16"], 0)
        >>> 连接.retr.return_value = (b"+OK", [b"Subject: hello", b"", b"Hi"], 0)
        >>> 获取最新N封邮件(连接, 1)
        [b'Subject: hello\\r\\n\\r\\nHi']
    """
    邮件列表 = []
    if isinstance(数量, bool) or not isinstance(数量, int) or 数量 <= 0:
        return 邮件列表
    try:
        _, 清单, _ = 服务器对象.list()
        编号列表 = sorted((int(行.split()[0]) for 行 in 清单), reverse=True)
        for 编号 in 编号列表[:数量]:
            _, 原文行, _ = 服务器对象.retr(编号)
            邮件列表.append(b"\r\n".join(原文行))
    except Exception:
        pass
    return 邮件列表


if __name__ == "__main__":
    from unittest.mock import Mock

    # 这里构造 POP3 服务器答复，不连接真实邮箱。
    邮箱 = Mock()
    邮箱.retr.side_effect = lambda 编号: (b"+OK", [f"Subject: mail-{编号}".encode(), b"", b"body"], 0)

    # 示例1：读取当前邮箱的一封邮件
    邮箱.list.return_value = (b"+OK", [f"{i} 40".encode() for i in range(1, 1+1)], 0)
    print(获取最新N封邮件(邮箱, 1))

    # 示例2：有多封邮件时确定编号和顺序
    邮箱.list.return_value = (b"+OK", [f"{i} 40".encode() for i in range(1, 4+1)], 0)
    print(获取最新N封邮件(邮箱, 2))

    # 示例3：邮箱中没有邮件
    邮箱.list.return_value = (b"+OK", [f"{i} 40".encode() for i in range(1, 0+1)], 0)
    print(获取最新N封邮件(邮箱, 1))

    # 示例4：请求零封
    邮箱.list.return_value = (b"+OK", [f"{i} 40".encode() for i in range(1, 1+1)], 0)
    print(获取最新N封邮件(邮箱, 0))

    # 示例5：读取过程中断
    邮箱.list.return_value = (b"+OK", [f"{i} 40".encode() for i in range(1, 2+1)], 0)
    邮箱.retr.side_effect = OSError("连接中断")
    print(获取最新N封邮件(邮箱, 2))

    # 示例6：从原文整理邮件主题清单
    from email.parser import BytesParser
    邮箱.list.return_value = (b"+OK", [f"{i} 40".encode() for i in range(1, 3+1)], 0)
    邮箱.retr.side_effect = lambda 编号: (b"+OK", [f"Subject: mail-{编号}".encode(), b"", b"body"], 0)
    结果 = 获取最新N封邮件(邮箱, 2)
    for 原文 in 结果 or []:
        print(BytesParser().parsebytes(原文)["Subject"])
