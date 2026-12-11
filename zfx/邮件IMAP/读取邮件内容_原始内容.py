def 读取邮件内容_原始内容(连接对象, 邮件ID):
    """通过邮件ID获取邮件的原始内容。

    功能说明:
        通过邮件ID获取邮件的原始内容。

    Args:
        连接对象 (imaplib.IMAP4_SSL | imaplib.IMAP4): 已连接的IMAP服务器对象。
        邮件ID (str): 要读取的邮件ID。

    Returns:
        bytes | None: 返回 RFC822 格式的邮件原始字节；服务器未确认读取或发生异常时返回 None。
    """
    try:
        # 获取邮件的原始数据
        状态, 数据 = 连接对象.fetch(邮件ID, "(RFC822)")
        if 状态 != "OK":
            return None

        # 原始邮件数据
        原始邮件 = 数据[0][1]
        return 原始邮件

    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import Mock

    # 使用模拟邮箱展示服务器回复。
    邮箱 = Mock()
    原文 = b"From: notice@example.org\r\nTo: reader@example.org\r\nSubject: Report\r\n\r\nDaily report"

    # 示例1：读取一封纯文本邮件
    邮箱.fetch.return_value = ("OK", [(b"7 (RFC822)", 原文)])
    print(读取邮件内容_原始内容(邮箱, b"7"))

    # 示例2：读取含 UTF-8 主题的邮件
    中文主题 = 原文.replace(b"Report", b"=?utf-8?b?5pel5oql?=")
    邮箱.fetch.return_value = ("OK", [(b"7 (RFC822)", 中文主题)])
    print(读取邮件内容_原始内容(邮箱, b"7"))

    # 示例3：缺少邮件内容
    邮箱.fetch.return_value = ("OK", [])
    print(读取邮件内容_原始内容(邮箱, b"7"))

    # 示例4：编号不存在
    邮箱.fetch.return_value = ("NO", [])
    print(读取邮件内容_原始内容(邮箱, b"7"))

    # 示例5：读取中断
    邮箱.fetch.side_effect = ConnectionError()
    print(读取邮件内容_原始内容(邮箱, b"7"))

    # 示例6：将到达的通知整理成摘要
    邮箱.fetch.side_effect = None
    邮箱.fetch.return_value = ("OK", [(b"7 (RFC822)", 原文)])
    结果 = 读取邮件内容_原始内容(邮箱, b"7")
    if 结果:
        from email.parser import BytesParser
        信件 = BytesParser().parsebytes(结果)
        print(信件["Subject"], "共", len(结果), "字节")
