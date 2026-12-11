from collections.abc import Mapping
from pymysql.connections import Connection

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.mysqlx"

from .._mysql写入 import _写入会话


def 插入记录(连接: Connection, 表名: str, 记录: Mapping, *, 跳过重复: bool = False) -> int:
    """用一个字段字典新增一条记录，返回插入的行数。

    功能说明:
        值会用占位符绑定。

        可设 跳过重复=True，只在数据库返回唯一键冲突 1062 时返回 0。其他错误直接抛出。
        与 批量插入记录 使用同一事务约定；可放进 with 事务(连接) 与其他写入一起提交。

    Args:
        连接 (Connection): 执行本次数据库操作的 PyMySQL 连接。
        表名 (str): 要操作的数据表名称，传名称本身。
        记录 (Mapping): 要插入的一行，键为列名，值为写入的数据。
        跳过重复 (bool): 遇到唯一键冲突时是否按该入口的重复处理策略执行。

    Returns:
        int: 本次写入实际影响的行数。
    """
    return _写入会话(连接).插入字段行(表名, (记录,), 1, 跳过重复)


if __name__ == "__main__":
    from unittest.mock import MagicMock

    连接 = MagicMock(client_flag=0)
    游标 = 连接.cursor.return_value.__enter__.return_value
    连接.get_autocommit.return_value = True
    连接.server_status = 2
    from pymysql.err import IntegrityError
    游标.executemany.side_effect = lambda SQL, 批次: len(批次)

    # 示例1：插入一本书
    print(插入记录(连接, 'books', {'title': '春日'}))

    # 示例2：含空值
    print(插入记录(连接, 'books', {'title': '夏夜', 'note': None}))

    # 示例3：字符串中有引号也使用参数绑定
    print(插入记录(连接, 'books', {'title': "Alice's book"}))
    print(游标.executemany.call_args)

    # 示例4：拒绝无字段记录
    try:
        插入记录(连接, 'books', {})
    except ValueError as 错误:
        print(错误)

    # 示例5：已存在的唯一键
    游标.execute.side_effect = IntegrityError(1062, '重复会员号')
    print(插入记录(连接, '会员', {'会员号': 'A12'}, 跳过重复=True))

    # 示例6：登记本日新会员时报告是否首次出现
    游标.execute.side_effect = [1, IntegrityError(1062, '重复会员号')]
    for 编号 in ['A12', 'A12']:
        增加 = 插入记录(连接, '会员', {'会员号': 编号}, 跳过重复=True)
        print(编号, '新会员' if 增加 else '此前已登记')
