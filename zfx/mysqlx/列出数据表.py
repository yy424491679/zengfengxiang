from pymysql.connections import Connection


def 列出数据表(连接: Connection) -> list[str]:
    """列出当前数据库中可见的普通数据表名称，按名称排序；视图不在结果中。

    功能说明:
        列出当前数据库中可见的普通数据表名称，按名称排序；视图不在结果中。

    Args:
        连接 (Connection): 执行本次数据库操作的 PyMySQL 连接。

    Returns:
        list[str]: 表名列表。空库返回 []。没有选择数据库时也会得到空列表。查询异常直接抛出。
    """
    with 连接.cursor() as 游标:
        游标.execute("SELECT TABLE_NAME FROM information_schema.TABLES "
                   "WHERE TABLE_SCHEMA = DATABASE() AND TABLE_TYPE = 'BASE TABLE' ORDER BY TABLE_NAME")
        return [行["TABLE_NAME"] if isinstance(行, dict) else 行[0] for 行 in 游标.fetchall()]


if __name__ == "__main__":
    from unittest.mock import MagicMock

    连接 = MagicMock(client_flag=0)
    游标 = 连接.cursor.return_value.__enter__.return_value

    # 示例1：列出普通表
    游标.fetchall.return_value = [('books',), ('loans',)]
    print(列出数据表(连接))

    # 示例2：没有数据表
    游标.fetchall.return_value = []
    print(列出数据表(连接))

    # 示例3：字典游标
    游标.fetchall.return_value = [{'TABLE_NAME': '会员'}]
    print(列出数据表(连接))

    # 示例4：判断表是否可见
    print('会员' in 列出数据表(连接))

    # 示例5：定位查询错误
    游标.execute.side_effect = OSError('模拟断线')
    try:
        列出数据表(连接)
    except OSError as 错误:
        print(错误)
    游标.execute.side_effect = None

    # 示例6：核对报表所需数据表
    必需表 = {'会员', '借阅'}
    现有表 = set(列出数据表(连接))
    print('缺少', sorted(必需表 - 现有表))
