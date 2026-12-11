def 获取最新N封邮件(服务器对象, 数量):
    """按当前 POP3 会话的邮件编号从大到小，读取最多指定数量的邮件原文。

    参数：
        服务器对象：已登录的 POP3 或 POP3_SSL 连接。
        数量：需要读取的封数，传入正整数。超过可用邮件数时只返回现有邮件。

    返回值：
        返回字节串列表，每个元素是一封邮件的完整原文，各行以回车换行符连接。
        空邮箱、数量无效或取得编号列表失败时返回空列表。读取中断时返回已取到的邮件。

    使用说明：
        顺序依据服务器提供的编号，与邮件正文中的发送时间无关。已标记删除的邮件
        不在本次读取范围内。连接由调用者管理。

    示例：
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
