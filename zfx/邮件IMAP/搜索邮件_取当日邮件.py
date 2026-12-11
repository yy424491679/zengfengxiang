import datetime


def 搜索邮件_取当日邮件(连接对象):
    """获取当天的邮件。

    功能说明:
        获取当天的邮件。

    Args:
        连接对象 (IMAP4_SSL): IMAP4_SSL 连接对象。

    Returns:
        list[bytes]: 返回当前文件夹内符合条件的邮件序号，每个序号是字节串；没有命中或请求失败时返回空列表。
    """
    try:
        # 获取当前日期
        today = datetime.date.today()

        # 格式化日期为 IMAP 标准格式: "DD-Mmm-YYYY"
        # 例如 "04-May-2024"
        month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        formatted_date = f"{today.day:02d}-{month_names[today.month - 1]}-{today.year}"

        # 构建IMAP搜索条件
        search_condition = f'ON "{formatted_date}"'

        # 使用 search 方法根据搜索条件查找邮件
        status, email_data = 连接对象.search(None, search_condition)

        # 如果搜索失败，返回空列表
        if status != "OK":
            return []

        # 返回符合条件的邮件ID列表
        email_id_list = email_data[0].split()
        return email_id_list

    except Exception:
        return []


if __name__ == "__main__":
    from unittest.mock import Mock

    # 使用模拟邮箱展示服务器回复。
    邮箱 = Mock()

    # 示例1：取得匹配邮件的序号
    邮箱.search.return_value = ("OK", [b"2 5"])
    print(搜索邮件_取当日邮件(邮箱))

    # 示例2：查看发送给服务器的过滤条件
    搜索邮件_取当日邮件(邮箱)
    print(邮箱.search.call_args)

    # 示例3：没有匹配邮件
    邮箱.search.return_value = ("OK", [b""])
    print(搜索邮件_取当日邮件(邮箱))

    # 示例4：服务器拒绝条件
    邮箱.search.return_value = ("NO", [])
    print(搜索邮件_取当日邮件(邮箱))

    # 示例5：连接已中断
    邮箱.search.side_effect = ConnectionError("模拟断线")
    print(搜索邮件_取当日邮件(邮箱))

    # 示例6：按搜索结果生成待检查序号清单
    邮箱.search.side_effect = None
    邮箱.search.return_value = ("OK", [b"4 7 11"])
    待检查 = 搜索邮件_取当日邮件(邮箱)
    print({"匹配数": len(待检查), "邮件序号": [int(序号) for 序号 in 待检查]})
