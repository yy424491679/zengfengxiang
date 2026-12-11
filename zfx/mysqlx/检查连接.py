from pymysql.connections import Connection
from pymysql.err import InterfaceError, OperationalError


def 检查连接(连接: Connection) -> bool:
    """请求服务器回复一次 ping，判断当前连接是否仍可用。

    功能说明:
        请求服务器回复一次 ping，判断当前连接是否仍可用。

    Args:
        连接 (Connection): 执行本次数据库操作的 PyMySQL 连接。

    Returns:
        bool: 收到回复返回 True；连接已关闭或出现驱动通信错误返回 False。
        此函数不会重新登录。检查与下一个 SQL 之间仍有断线的可能，写入错误应在写入处处理。
    """
    if not 连接.open:
        return False
    try:
        连接.ping(reconnect=False)
    except (InterfaceError, OperationalError, OSError):
        return False
    return True


if __name__ == "__main__":
    from unittest.mock import MagicMock

    连接 = MagicMock(client_flag=0)
    游标 = 连接.cursor.return_value.__enter__.return_value

    # 示例1：查看可用连接
    print(检查连接(连接))

    # 示例2：已关闭时跳过 ping
    连接.open = False
    print(检查连接(连接))

    # 示例3：模拟连接丢失
    连接.open = True
    连接.ping.side_effect = OperationalError(2013, '失去响应')
    print(检查连接(连接))

    # 示例4：接口已断开
    连接.ping.side_effect = InterfaceError(0, '')
    print(检查连接(连接))

    # 示例5：核对检查不会重连
    连接.ping.side_effect = None
    print(检查连接(连接), 连接.ping.call_args)

    # 示例6：为两个门店生成连通性报告
    门店 = {'一店': 连接, '二店': MagicMock(open=False)}
    print({名称: 检查连接(库) for 名称, 库 in 门店.items()})
