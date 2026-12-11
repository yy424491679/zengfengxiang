def 搜索邮件_自定义条件(连接对象, 搜索条件="ALL"):
    """在 IMAP 邮箱中根据指定条件搜索邮件。

    功能说明:
        在 IMAP 邮箱中根据指定条件搜索邮件。

    Args:
        连接对象 (IMAP4_SSL): 已建立的 IMAP 连接对象（使用 连接服务器 返回的对象）。
        搜索条件 (str): IMAP 搜索命令的标准字符串形式。默认为 "ALL"，表示搜索所有邮件。可以使用其他条件进行过滤，如：
            - "FROM"：按发件人搜索，例如 'FROM "someone@example.com"'。
            - "TO"：按收件人搜索，例如 'TO "someone@example.com"'。
            - "SUBJECT"：按主题搜索，例如 'SUBJECT "Important Email"'。
            - "SINCE"：按日期搜索，例如 'SINCE "1-Jan-2024"'。
            - "BEFORE"：按日期搜索，例如 'BEFORE "31-Dec-2024"'。
            - "UNSEEN"：搜索未读邮件。
            - "FLAGGED"：搜索已标记的邮件。
            - "DELETED"：搜索已删除邮件等。
            - 组合条件：例如，`'(UNSEEN) (FROM "someone@example.com")'` 或 `'(SINCE "1-Jan-2024") (SUBJECT "Meeting")'`。

    Returns:
        list[bytes]: 返回当前文件夹内符合条件的邮件序号，每个序号是字节串；没有命中或请求失败时返回空列表。

    Notes:
        - 搜索条件必须符合 IMAP 标准的字符串格式。例如 `FROM "someone@example.com"` 或 `(SUBJECT "test")`。
        - 可以使用逻辑运算符组合多个条件，如使用括号 `()` 将条件分组。

    Examples:
        - # 使用默认搜索条件，获取所有邮件
          邮件ID列表 = 搜索邮件_自定义条件(连接对象)

        - # 搜索发件人为 "someone@example.com" 的邮件
          邮件ID列表 = 搜索邮件_自定义条件(连接对象, 'FROM "someone@example.com"')

        - # 搜索主题包含 "important" 的未读邮件
          邮件ID列表 = 搜索邮件_自定义条件(连接对象, '(UNSEEN) (SUBJECT "important")')

        - # 搜索2024年1月1日之后的邮件
          邮件ID列表 = 搜索邮件_自定义条件(连接对象, 'SINCE "1-Jan-2024"')

        - # 组合条件：获取2024年1月1日之后且主题包含 "meeting" 的未读邮件
          搜索条件 = '(SINCE "1-Jan-2024") (SUBJECT "meeting") (UNSEEN)'
          邮件ID列表 = 搜索邮件_自定义条件(连接对象, 搜索条件)
    """
    try:
        状态, 邮件数据 = 连接对象.search(None, 搜索条件)
        if 状态 != "OK":
            return []
        邮件ID列表 = 邮件数据[0].split()
        return 邮件ID列表
    except Exception:
        return []


if __name__ == "__main__":
    from unittest.mock import Mock

    # 使用模拟邮箱展示服务器回复。
    邮箱 = Mock()

    # 示例1：取得匹配邮件的序号
    邮箱.search.return_value = ("OK", [b"2 5"])
    print(搜索邮件_自定义条件(邮箱, "UNSEEN"))

    # 示例2：查看发送给服务器的过滤条件
    搜索邮件_自定义条件(邮箱, "UNSEEN")
    print(邮箱.search.call_args)

    # 示例3：没有匹配邮件
    邮箱.search.return_value = ("OK", [b""])
    print(搜索邮件_自定义条件(邮箱, "UNSEEN"))

    # 示例4：服务器拒绝条件
    邮箱.search.return_value = ("NO", [])
    print(搜索邮件_自定义条件(邮箱, "UNSEEN"))

    # 示例5：连接已中断
    邮箱.search.side_effect = ConnectionError("模拟断线")
    print(搜索邮件_自定义条件(邮箱, "UNSEEN"))

    # 示例6：按搜索结果生成待检查序号清单
    邮箱.search.side_effect = None
    邮箱.search.return_value = ("OK", [b"4 7 11"])
    待检查 = 搜索邮件_自定义条件(邮箱, "UNSEEN")
    print({"匹配数": len(待检查), "邮件序号": [int(序号) for 序号 in 待检查]})
