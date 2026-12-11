def 选择文件夹(连接对象, 文件夹名称, readonly=False):
    """选择指定的邮箱文件夹，默认允许修改邮件。

    功能说明:
        选择指定的邮箱文件夹，默认允许修改邮件。

    Args:
        连接对象 (imaplib.IMAP4): 使用 连接函数 返回的连接对象（IMAP4_SSL 或 IMAP4）。
        文件夹名称 (str): 要选择的文件夹名称（例如 "INBOX"）。
        readonly (bool): 是否只读。默认为 False，表示可以修改邮件；True 表示只能读取。

    Returns:
        bool: 选择成功返回 True，失败返回 False。

    Notes:
        小提示：
            - 常用的IMAP邮箱文件夹名称包括：
            - 收件箱： "INBOX"
            - 草稿箱： "Drafts"
            - 已发送： "Sent"
            - 垃圾邮件： "Junk"
            - 垃圾箱： "Trash"
            - 存档： "Archive"
            - 不同的邮件服务提供商可能使用不同的文件夹名称，但这些是较为常见的标准文件夹。您也可以根据需要检查服务器上实际存在的文件夹名称
    """
    try:
        # 使用 select 方法选择文件夹，readonly决定是否可以修改文件夹中的邮件
        status, messages = 连接对象.select(文件夹名称, readonly=readonly)
        if status == "OK":
            return True
        else:
            return False
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 使用模拟邮箱展示服务器回复。
    邮箱 = Mock()
    邮箱.select.return_value = ("OK", [b"3"])

    # 示例1：完成正常会话操作
    print(选择文件夹(邮箱, "INBOX"))

    # 示例2：选择只读草稿箱
    选择文件夹(邮箱, "Drafts", readonly=True)
    print(邮箱.select.call_args)

    # 示例3：没有连接对象
    print(选择文件夹(None, "INBOX"))

    # 示例4：文件夹被拒绝
    邮箱.select.return_value = ("NO", [])
    print(选择文件夹(邮箱, "INBOX"))

    # 示例5：连接超时
    邮箱.select.side_effect = TimeoutError()
    print(选择文件夹(邮箱, "INBOX"))

    # 示例6：根据会话结果安排后续步骤
    邮箱.select.side_effect = None
    邮箱.select.return_value = ("OK", [b"3"])
    if 选择文件夹(邮箱, "INBOX", readonly=True):
        邮箱.search.return_value = ("OK", [b"2 3"])
        print("未读邮件序号", 邮箱.search(None, "UNSEEN")[1][0].split())
