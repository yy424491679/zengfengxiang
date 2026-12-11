def 搜索邮件_按发件人(连接对象, 发件人):
    """根据发件人搜索邮件。

    功能说明:
        根据发件人搜索邮件。

    Args:
        连接对象 (IMAP4_SSL 或 IMAP4): 已建立的 IMAP 连接对象。支持加密（SSL）和非加密（普通）协议。
        发件人 (str): 要搜索的发件人邮箱。

    Returns:
        list[bytes]: 返回当前文件夹内符合条件的邮件序号，每个序号是字节串；没有命中或请求失败时返回空列表。

    Examples:
        邮件ID列表 = 搜索邮件_按发件人(连接对象, "someone@example.com")
    """
    try:
        搜索条件 = f'FROM "{发件人}"'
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
    print(搜索邮件_按发件人(邮箱, "notice@example.org"))

    # 示例2：查看发送给服务器的过滤条件
    搜索邮件_按发件人(邮箱, "notice@example.org")
    print(邮箱.search.call_args)

    # 示例3：没有匹配邮件
    邮箱.search.return_value = ("OK", [b""])
    print(搜索邮件_按发件人(邮箱, "notice@example.org"))

    # 示例4：服务器拒绝条件
    邮箱.search.return_value = ("NO", [])
    print(搜索邮件_按发件人(邮箱, "notice@example.org"))

    # 示例5：连接已中断
    邮箱.search.side_effect = ConnectionError("模拟断线")
    print(搜索邮件_按发件人(邮箱, "notice@example.org"))

    # 示例6：按搜索结果生成待检查序号清单
    邮箱.search.side_effect = None
    邮箱.search.return_value = ("OK", [b"4 7 11"])
    待检查 = 搜索邮件_按发件人(邮箱, "notice@example.org")
    print({"匹配数": len(待检查), "邮件序号": [int(序号) for 序号 in 待检查]})
