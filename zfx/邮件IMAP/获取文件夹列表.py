def 获取文件夹列表(连接对象):
    """获取邮箱中的所有文件夹列表。

    功能说明:
        获取邮箱中的所有文件夹列表。

    Args:
        连接对象 (imaplib.IMAP4): 使用 连接函数 返回的连接对象（IMAP4_SSL 或 IMAP4）。

    Returns:
        list[str]: 返回从服务器答复中取出的文件夹名称；无法取得列表时返回空列表。
    """
    try:
        # 获取邮箱中的所有文件夹
        文件夹列表 = []
        status, data = 连接对象.list()
        if status == "OK":
            # data 是一个列表，每个元素表示一个文件夹信息
            for folder_info in data:
                folder_name = folder_info.decode().split(' "/" ')[-1]  # 解析文件夹名称
                文件夹列表.append(folder_name)
        return 文件夹列表
    except Exception:
        return []


if __name__ == "__main__":
    from unittest.mock import Mock

    # 使用模拟邮箱展示服务器回复。
    邮箱 = Mock()

    # 示例1：列出收件箱
    邮箱.list.return_value = ("OK", [b'() "/" INBOX'])
    print(获取文件夹列表(邮箱))

    # 示例2：同级文件夹
    邮箱.list.return_value = ("OK", [b'() "/" INBOX', b'() "/" Drafts'])
    print(获取文件夹列表(邮箱))

    # 示例3：无文件夹
    邮箱.list.return_value = ("OK", [])
    print(获取文件夹列表(邮箱))

    # 示例4：服务端拒绝
    邮箱.list.return_value = ("NO", [])
    print(获取文件夹列表(邮箱))

    # 示例5：连接异常
    邮箱.list.side_effect = OSError()
    print(获取文件夹列表(邮箱))

    # 示例6：从可用目录选择草稿箱
    邮箱.list.side_effect = None
    邮箱.list.return_value = ("OK", [b'() "/" INBOX', b'() "/" Drafts'])
    目录 = 获取文件夹列表(邮箱)
    print("Drafts" if "Drafts" in 目录 else "INBOX")
