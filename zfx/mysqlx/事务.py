from contextlib import AbstractContextManager
from pymysql.connections import Connection

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.mysqlx"

from .._mysql写入 import _写入会话


def 事务(连接: Connection) -> AbstractContextManager[Connection]:
    """让同一个连接上的多次 InnoDB 写入一起生效。

    功能说明:
        正常离开 with 时提交，异常离开时回滚。

    Args:
        连接 (Connection): 执行本次数据库操作的 PyMySQL 连接。

    Returns:
        AbstractContextManager[Connection]: 管理本次数据库事务的上下文对象。进入 with 得到传入的连接；正常退出提交，异常退出回滚。

    Notes:
        用 连接数据库 创建的专用连接，保持自动提交开启。with 返回传入的同一连接。
        可嵌套本函数；内层使用保存点。异常须离开相应的 with 才触发回滚。
        请只执行支持事务的 DML，不在块中手动提交、关闭连接或执行会隐式提交的 DDL。
        不可与外部手工事务混用，也不可在多个线程之间共享同一个连接。
        提交失败时原始异常会抛出，连接将被关闭；可能已提交，务必核对后再决定是否重试。
    """
    return _写入会话(连接).事务范围()


if __name__ == "__main__":
    from unittest.mock import MagicMock

    连接 = MagicMock(client_flag=0)
    游标 = 连接.cursor.return_value.__enter__.return_value
    连接.get_autocommit.return_value = True
    连接.server_status = 2

    # 示例1：正常完成后提交
    with 事务(连接) as 会话:
        print(会话 is 连接)
    print(连接.commit.call_count)

    # 示例2：空事务
    with 事务(连接):
        pass

    # 示例3：异常会回滚
    try:
        with 事务(连接):
            raise ValueError('数量不足')
    except ValueError:
        print(连接.rollback.called)

    # 示例4：在已有的托管事务中使用保存点
    with 事务(连接):
        with 事务(连接):
            print('使用同一个连接')

    # 示例5：拒绝手工管理的事务
    连接.get_autocommit.return_value = False
    try:
        with 事务(连接):
            pass
    except ValueError as 错误:
        print(错误)
    连接.get_autocommit.return_value = True

    # 示例6：同步库存和流水，两条语句统一提交
    with 事务(连接):
        with 连接.cursor() as 游标:
            游标.execute('UPDATE books SET stock=stock-1 WHERE id=%s', (7,))
            游标.execute('INSERT INTO loans(book_id) VALUES (%s)', (7,))
    print(游标.execute.call_args_list[-2:])
