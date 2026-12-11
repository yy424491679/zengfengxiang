from __future__ import annotations

from typing import Any, Iterable, List, Optional, Sequence, Tuple


def 执行SQL_查询(
    连接对象,
    SQL: str,
    参数: Optional[Sequence[Any]] = None,
) -> List[Tuple[Any, ...]]:
    """执行 SELECT 查询并返回结果列表。

    功能说明:
        执行 SELECT 查询并返回结果列表。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 连接对象。
        SQL (str): 要执行的 SQL 语句（建议为 SELECT）。
        参数 (Optional[Sequence[Any]]): 参数化占位符对应的值。

    Returns:
        list[tuple]:
            - 成功：查询结果列表。
            - 失败：空列表。

    Notes:
        - 用于执行 SELECT 类查询；
        - 返回 fetchall() 的结果（list[tuple]）；
        - 任何异常返回空列表；
        - 不打印、不抛异常。
    """
    try:
        if not isinstance(SQL, str) or not SQL.strip():
            return []

        with 连接对象.cursor() as 游标:
            if 参数 is not None:
                游标.execute(SQL, tuple(参数))
            else:
                游标.execute(SQL)
            return 游标.fetchall() or []

    except Exception:
        return []


if __name__ == "__main__":
    from unittest.mock import MagicMock

    # 记录发出的 SQL，并模拟返回值。所有示例均在本机运行。
    连接 = MagicMock()
    游标 = 连接.cursor.return_value.__enter__.return_value
    游标.fetchall.return_value = [(17, "春日"), (29, "夏夜")]

    # 示例1：读取图书馆样例数据
    print(执行SQL_查询(连接, "SELECT id, title FROM books WHERE copies > %s", [0]))

    # 示例2：查看表、字段和筛选参数
    执行SQL_查询(连接, "SELECT id, title FROM books WHERE copies > %s", [0])
    print(游标.execute.call_args)

    # 示例3：数据库中没有匹配记录
    游标.fetchall.return_value = []
    print(执行SQL_查询(连接, "SELECT id, title FROM books WHERE copies > %s", [0]))

    # 示例4：不合法的表名或空 SQL
    print(执行SQL_查询(连接, ""))

    # 示例5：数据库断线时的返回值
    游标.execute.side_effect = ConnectionError("模拟数据库断线")
    print(执行SQL_查询(连接, "SELECT id, title FROM books WHERE copies > %s", [0]))

    # 示例6：利用查询结果整理图书信息
    游标.execute.side_effect = None
    游标.fetchall.return_value = [(17, "春日"), (29, "夏夜")]
    结果 = 执行SQL_查询(连接, "SELECT id, title FROM books WHERE copies > %s", [0])
    print({编号: 书名 for 编号, 书名 in 结果})
