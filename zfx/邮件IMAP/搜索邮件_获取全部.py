def 搜索邮件_获取全部(连接对象):
    """获取当前已选择文件夹中所有邮件的ID列表。

    功能说明:
        获取当前已选择文件夹中所有邮件的ID列表。

    Args:
        连接对象 (imaplib.IMAP4): 使用 连接函数 返回的连接对象（IMAP4_SSL 或 IMAP4）。

    Returns:
        list[bytes]: 返回当前文件夹内符合条件的邮件序号，每个序号是字节串；没有命中或请求失败时返回空列表。
    """
    try:
        # 使用 search 方法根据 "ALL" 条件查找所有邮件
        status, email_ids = 连接对象.search(None, "ALL")
        if status == "OK":
            return email_ids[0].split()  # 返回邮件ID列表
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
    print(搜索邮件_获取全部(邮箱))

    # 示例2：查看发送给服务器的过滤条件
    搜索邮件_获取全部(邮箱)
    print(邮箱.search.call_args)

    # 示例3：没有匹配邮件
    邮箱.search.return_value = ("OK", [b""])
    print(搜索邮件_获取全部(邮箱))

    # 示例4：服务器拒绝条件
    邮箱.search.return_value = ("NO", [])
    print(搜索邮件_获取全部(邮箱))

    # 示例5：连接已中断
    邮箱.search.side_effect = ConnectionError("模拟断线")
    print(搜索邮件_获取全部(邮箱))

    # 示例6：按搜索结果生成待检查序号清单
    邮箱.search.side_effect = None
    邮箱.search.return_value = ("OK", [b"4 7 11"])
    待检查 = 搜索邮件_获取全部(邮箱)
    print({"匹配数": len(待检查), "邮件序号": [int(序号) for 序号 in 待检查]})
