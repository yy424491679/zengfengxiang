def 删除邮件(连接对象, 邮件ID列表):
    """标记并清除当前 IMAP 文件夹中的指定邮件。

    功能说明:
        标记并清除当前 IMAP 文件夹中的指定邮件。

    Args:
        连接对象 (imaplib.IMAP4): 已经选中可写文件夹的 IMAP 连接。
        邮件ID列表 (Iterable[str | bytes]): 可迭代的邮件序号，例如 [b"1", b"3"]。此接口使用序号，不接受 UID。

    Returns:
        bool: 所有标记和清除命令均获服务器确认时返回 True。传入空序列也返回 True。命令被拒绝或连接出错时返回 False。中途失败时，先前成功设置的标记可能保留。

    Notes:
        清除命令会永久删除当前文件夹内所有已标记为删除的邮件，包含此前设置的标记。
        空序列不会发送清除命令。邮件被清除后，后续邮件的序号可能变化。

    Examples:
        >>> from unittest.mock import Mock
        >>> 连接 = Mock()
        >>> 连接.store.return_value = ("OK", [])
        >>> 连接.expunge.return_value = ("OK", [])
        >>> 删除邮件(连接, [b"2"])
        True
    """
    try:
        已标记 = False
        for 邮件ID in 邮件ID列表:
            状态, _ = 连接对象.store(邮件ID, "+FLAGS", "\\Deleted")
            if 状态 not in ("OK", b"OK"):
                return False
            已标记 = True
        if not 已标记:
            return True
        状态, _ = 连接对象.expunge()
        return 状态 in ("OK", b"OK")
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 使用模拟邮箱展示服务器回复。
    邮箱 = Mock()
    邮箱.store.return_value = ("OK", [])
    邮箱.expunge.return_value = ("OK", [])

    # 示例1：标记并清除一封模拟邮件
    print(删除邮件(邮箱, [b"3"]))

    # 示例2：同时处理多封
    print(删除邮件(邮箱, [b"5", b"8"]))

    # 示例3：没有待删除项
    邮箱.reset_mock()
    print(删除邮件(邮箱, []), 邮箱.expunge.called)

    # 示例4：标记被拒绝
    邮箱.store.return_value = ("NO", [])
    print(删除邮件(邮箱, [b"2"]))

    # 示例5：服务器拒绝最终清除
    邮箱.store.return_value = ("OK", [])
    邮箱.expunge.return_value = ("NO", [])
    print(删除邮件(邮箱, [b"4"]))

    # 示例6：从测试清单中仅选取已确认过期的序号
    邮箱.expunge.return_value = ("OK", [])
    清单 = [(b"1", False), (b"2", True)]
    过期 = [序号 for 序号, 已过期 in 清单 if 已过期]
    print("模拟清除完成", 删除邮件(邮箱, 过期), 过期)
