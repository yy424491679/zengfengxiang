def 搜索邮件_按收件人(连接对象, 收件人邮箱):
    """通过收件人邮箱搜索邮件。

    功能说明:
        通过收件人邮箱搜索邮件。

    Args:
        连接对象 (imaplib.IMAP4_SSL | imaplib.IMAP4): 已连接的IMAP服务器对象。
        收件人邮箱 (str): 要搜索的收件人邮箱地址。

    Returns:
        list[bytes]: 返回当前文件夹内符合条件的邮件序号，每个序号是字节串；没有命中或请求失败时返回空列表。

    Notes:
        使用 IMAP 搜索语法中的 `TO` 关键字来根据收件人邮箱搜索邮件。
        IMAP 的 `TO` 关键字用于匹配邮件的收件人字段。如果没有使用正确的搜索关键字，
        可能会导致搜索失败或者返回不正确的结果。
    """
    try:
        # 选择邮件文件夹（默认选择收件箱）
        连接对象.select("inbox")

        # 使用IMAP的搜索条件，按收件人邮箱来搜索邮件
        状态, 数据 = 连接对象.search(None, f'TO "{收件人邮箱}"')

        if 状态 == "OK":
            邮件ID列表 = 数据[0].split()
            return 邮件ID列表
        else:
            return []

    except Exception:
        return []


if __name__ == "__main__":
    from unittest.mock import Mock

    # 使用模拟邮箱展示服务器回复。
    邮箱 = Mock()

    # 示例1：取得匹配邮件的序号
    邮箱.search.return_value = ("OK", [b"2 5"])
    print(搜索邮件_按收件人(邮箱, "reader@example.org"))

    # 示例2：查看发送给服务器的过滤条件
    搜索邮件_按收件人(邮箱, "reader@example.org")
    print(邮箱.search.call_args)

    # 示例3：没有匹配邮件
    邮箱.search.return_value = ("OK", [b""])
    print(搜索邮件_按收件人(邮箱, "reader@example.org"))

    # 示例4：服务器拒绝条件
    邮箱.search.return_value = ("NO", [])
    print(搜索邮件_按收件人(邮箱, "reader@example.org"))

    # 示例5：连接已中断
    邮箱.search.side_effect = ConnectionError("模拟断线")
    print(搜索邮件_按收件人(邮箱, "reader@example.org"))

    # 示例6：按搜索结果生成待检查序号清单
    邮箱.search.side_effect = None
    邮箱.search.return_value = ("OK", [b"4 7 11"])
    待检查 = 搜索邮件_按收件人(邮箱, "reader@example.org")
    print({"匹配数": len(待检查), "邮件序号": [int(序号) for 序号 in 待检查]})
