from pymysql.connections import Connection

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.mysqlx"

from .._mysql写入 import _写入会话


def 执行写入(连接: Connection, SQL: str, 参数=None) -> int:
    """执行一条参数化的 INSERT、UPDATE 或 DELETE，返回 MySQL 报告的受影响行数。

    功能说明:
        只接受以 INSERT、UPDATE、DELETE 或 REPLACE 开头的单条 DML。

    Args:
        连接 (Connection): 执行本次数据库操作的 PyMySQL 连接。
        SQL (str): 由程序提供的 SQL 语句，参数值通过单独的占位符绑定。
        参数 (Sequence | Mapping | None): 与 SQL 占位符对应的位置参数或命名参数；单个位置值可写成 (值,)。

    Returns:
        int: 此次写入受影响的行数。

    Notes:
        SQL 由程序提供。使用 %s 或 %(名字)s 绑定值，单个值写成 (值,)。
        参数可以省略。表名及字段名需要由程序选定，或通过 引用标识符 单独处理。
        以连接当前事务为准，本函数不会显式提交或回滚。遇到断线绝不自动重写。
        发生错误时直接抛出驱动异常，便于区分连接故障、SQL 错误和正常结果。
    """
    _写入会话(连接).检查写入语句(SQL)
    with 连接.cursor() as 游标:
        游标.execute(SQL, 参数)
        return 游标.rowcount


if __name__ == "__main__":
    from unittest.mock import MagicMock

    连接 = MagicMock(client_flag=0)
    游标 = 连接.cursor.return_value.__enter__.return_value
    游标.rowcount = 1

    # 示例1：插入借阅记录
    print(执行写入(连接, 'INSERT INTO loans(book_id) VALUES (%s)', (7,)))

    # 示例2：带参数更新
    print(执行写入(连接, 'UPDATE books SET stock=%s WHERE id=%s', (6, 7)))

    # 示例3：没有记录被改变
    游标.rowcount = 0
    print(执行写入(连接, 'DELETE FROM books WHERE id=%s', (99,)))

    # 示例4：命名参数
    print(执行写入(连接, 'DELETE FROM loans WHERE book_id=%(编号)s', {'编号': 7}))

    # 示例5：驱动错误原样上报
    游标.execute.side_effect = ValueError('模拟字段不存在')
    try:
        执行写入(连接, 'UPDATE books SET unknown=%s', (1,))
    except ValueError as 错误:
        print(错误)
    游标.execute.side_effect = None

    # 示例6：仅当库存足够时扣减，并检查影响行数
    游标.rowcount = 1
    影响行数 = 执行写入(连接, 'UPDATE books SET stock=stock-%s WHERE id=%s AND stock>=%s', (2, 7, 2))
    print('扣减完成' if 影响行数 == 1 else '请复查库存')
