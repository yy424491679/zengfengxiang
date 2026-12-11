from pymysql.connections import Connection
from pymysql.cursors import DictCursor


def 查询一条(连接: Connection, SQL: str, 参数=None) -> dict | None:
    """功能说明:
        读取查询结果的第一行，返回字段名到值的字典；没有匹配行时返回 None。

    参数：SQL 由程序提供。使用 %s 或 %(名字)s 绑定值，单个值写成 (值,)。
    参数可以省略。表名及字段名需要由程序选定，或通过 引用标识符 单独处理。
    字段重名时请在 SQL 中用 AS 取不同别名。
    发生错误时直接抛出驱动异常，便于区分连接故障、SQL 错误和正常结果。
    """
    with 连接.cursor(DictCursor) as 游标:
        游标.execute(SQL, 参数)
        return 游标.fetchone()


if __name__ == "__main__":
    from unittest.mock import MagicMock

    连接 = MagicMock(client_flag=0)
    游标 = 连接.cursor.return_value.__enter__.return_value
    游标.fetchone.return_value = {"书名": "春日"}

    # 示例1：查询图书名称
    print(查询一条(连接, 'SELECT title AS 书名 FROM books'))

    # 示例2：按编号查找
    print(查询一条(连接, 'SELECT title AS 书名 FROM books WHERE id=%s', (7,)))

    # 示例3：没有匹配记录
    游标.fetchone.return_value = None
    print(查询一条(连接, 'SELECT title FROM books WHERE id=%s', (-1,)))

    # 示例4：命名参数
    print(查询一条(连接, 'SELECT title FROM books WHERE id=%(编号)s', {'编号': 7}))

    # 示例5：数据库异常保留原始原因
    游标.execute.side_effect = ValueError('模拟查询失败')
    try:
        查询一条(连接, 'SELECT missing FROM books')
    except ValueError as 错误:
        print(错误)
    游标.execute.side_effect = None

    # 示例6：查询低库存书目，整理采购提醒
    游标.fetchone.return_value = {"书名": "春日", "余量": 2}
    结果 = 查询一条(连接, 'SELECT title AS 书名, stock AS 余量 FROM books WHERE stock<%s ORDER BY stock LIMIT 5', (3,))
    if 结果 is not None:
        print(结果["书名"], 结果["余量"])
