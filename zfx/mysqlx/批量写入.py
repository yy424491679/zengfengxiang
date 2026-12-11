from pymysql.connections import Connection

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.mysqlx"

from .._mysql写入 import _写入会话


def 批量写入(连接: Connection, SQL: str, 参数序列, *, 每批条数: int = 500) -> int:
    """让一条参数化写入语句处理多组参数，按批交给驱动。

    功能说明:
        整次调用共用一个事务。

        只接受以 INSERT、UPDATE、DELETE 或 REPLACE 开头的单条 DML。

    Args:
        连接 (Connection): 执行本次数据库操作的 PyMySQL 连接。
        SQL (str): 由程序提供的 SQL 语句，参数值通过单独的占位符绑定。
        参数序列 (Iterable): 每一项是一组 SQL 绑定参数，按批提交。
        每批条数 (int): 每次交给数据库处理或从游标读取的最大行数，须为正整数。

    Returns:
        int: 所有批次的受影响行数之和。空输入返回 0。内存中最多保留本批参数。
        任一批或输入生成器出错时回滚本次调用，异常原样抛出。可嵌套在 事务 中。
        适用于支持事务的表和 DML；如果提交时连接中断，请先核对结果再决定是否重试。

    Notes:
        参数序列可传列表或生成器，每项是位置参数组或命名参数字典。每批条数须为正整数。
    """
    return _写入会话(连接).分批执行(SQL, 参数序列, 每批条数)


if __name__ == "__main__":
    from unittest.mock import MagicMock

    连接 = MagicMock(client_flag=0)
    游标 = 连接.cursor.return_value.__enter__.return_value
    连接.get_autocommit.return_value = True
    连接.server_status = 2
    游标.executemany.side_effect = lambda SQL, 批次: len(批次)
    语句 = "INSERT INTO books(id, title) VALUES (%s, %s)"

    # 示例1：插入两行
    print(批量写入(连接, 语句, [(1, '春日'), (2, '夏夜')]))

    # 示例2：空输入
    print(批量写入(连接, 语句, []))

    # 示例3：生成器分批
    print(批量写入(连接, 语句, ((编号, str(编号)) for 编号 in range(5)), 每批条数=2))

    # 示例4：拒绝零批量
    try:
        批量写入(连接, 语句, [], 每批条数=0)
    except ValueError as 错误:
        print(错误)

    # 示例5：驱动报错时回滚
    游标.executemany.side_effect = OSError('模拟中断')
    try:
        批量写入(连接, 语句, [(3, '冬雪')])
    except OSError as 错误:
        print(错误, 连接.rollback.called)

    # 示例6：按书名生成次日到货清单并统计写入数量
    游标.executemany.side_effect = lambda SQL, 批次: len(批次)
    待收 = ['早春', '晚秋', '寒冬']
    行数 = 批量写入(连接, 语句, enumerate(待收, start=10), 每批条数=2)
    print('已登记', 行数, '本')
