from collections.abc import Iterable, Mapping
from pymysql.connections import Connection

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.mysqlx"

from .._mysql写入 import _写入会话


def 批量插入记录(连接: Connection, 表名: str, 记录序列: Iterable[Mapping], *,
            每批条数: int = 500, 跳过重复: bool = False) -> int:
    """将一组字段字典插入同一张表。

    功能说明:
        正常返回实际插入行数，空输入返回 0。

    Args:
        连接 (Connection): 执行本次数据库操作的 PyMySQL 连接。
        表名 (str): 要操作的数据表名称，传名称本身。
        记录序列 (Iterable[Mapping]): 待插入的多行数据，每项是由列名映射到值的字典。
        每批条数 (int): 每次交给数据库处理或从游标读取的最大行数，须为正整数。
        跳过重复 (bool): 遇到唯一键冲突时是否按该入口的重复处理策略执行。

    Returns:
        int: 所有批次成功插入的总行数；空输入或跳过全部重复行时为 0。

    Notes:
        每个字典使用相同的字段名，可以不同顺序。值由驱动绑定。每批条数控制每次发送的上限。
        默认为整批插入，任一错误使本次调用回滚。使用 跳过重复=True 时，为区分每条记录，
        在同一事务内逐行发送，只跳过 MySQL 错误 1062（唯一键冲突）。其他错误照常抛出。
        按某个业务编号去重时，请先在数据库中为它建立 UNIQUE 或 PRIMARY KEY。
    """
    return _写入会话(连接).插入字段行(表名, 记录序列, 每批条数, 跳过重复)


if __name__ == "__main__":
    from pymysql.err import IntegrityError
    from unittest.mock import MagicMock

    连接 = MagicMock(client_flag=0)
    游标 = 连接.cursor.return_value.__enter__.return_value
    连接.get_autocommit.return_value = True
    连接.server_status = 2
    游标.executemany.side_effect = lambda SQL, 批次: len(批次)

    # 示例1：插入字典列表
    print(批量插入记录(连接, 'books', [{'id': 1}, {'id': 2}]))

    # 示例2：没有待写记录
    print(批量插入记录(连接, 'books', []))

    # 示例3：字段顺序可不同
    print(批量插入记录(连接, 'books', [{'id': 1, 'title': '春日'}, {'title': '冬夜', 'id': 2}]))

    # 示例4：不同字段会提示行号
    try:
        批量插入记录(连接, 'books', [{'id': 1}, {'uid': 2}])
    except ValueError as 错误:
        print(错误)

    # 示例5：已建唯一键，允许跳过重复
    游标.execute.side_effect = [1, IntegrityError(1062, '主键重复')]
    print(批量插入记录(连接, 'books', [{'id': 1}, {'id': 1}], 跳过重复=True))

    # 示例6：导入会员时区分新增和已存在
    名单 = [{'会员号': 'A12'}, {'会员号': 'A99'}, {'会员号': 'A12'}]
    游标.execute.side_effect = [1, 1, IntegrityError(1062, '重复会员')]
    新增 = 批量插入记录(连接, '会员', 名单, 跳过重复=True)
    print('新增', 新增, '重复', len(名单) - 新增)
