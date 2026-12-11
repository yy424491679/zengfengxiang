from pymysql.connections import Connection


def 关闭连接(连接: Connection) -> None:
    """功能说明:
        关闭已打开的 MySQL 连接，释放它在服务器上占用的会话。

    可以重复关闭同一连接。函数返回 None，关闭失败会抛出驱动异常。
    在事务上下文退出后再关闭连接，便于区分提交和关闭阶段的错误。
    """
    if 连接.open:
        连接.close()


if __name__ == "__main__":
    from unittest.mock import MagicMock

    连接 = MagicMock(client_flag=0)
    游标 = 连接.cursor.return_value.__enter__.return_value

    # 示例1：关闭可用连接
    关闭连接(连接)
    print(连接.close.called)

    # 示例2：已关闭连接
    连接.open = False
    print(关闭连接(连接))

    # 示例3：重复关闭
    关闭连接(连接)
    print(连接.close.call_count)

    # 示例4：处理驱动的关闭异常
    连接.open = True
    连接.close.side_effect = OSError('模拟网络问题')
    try:
        关闭连接(连接)
    except OSError as 错误:
        print(错误)

    # 示例5：重新取得的连接也要单独关闭
    新连接 = MagicMock(open=True)
    关闭连接(新连接)
    print(新连接.close.call_count)

    # 示例6：无论报表是否成功都释放连接
    try:
        print('生成报表')
    finally:
        关闭连接(新连接)
