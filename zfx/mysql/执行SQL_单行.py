from __future__ import annotations

from typing import Any, Optional, Sequence, Tuple


def 执行SQL_单行(
    连接对象,
    SQL: str,
    参数: Optional[Sequence[Any]] = None,
) -> Optional[Tuple[Any, ...]]:
    """执行 SELECT 查询并返回单行结果。

    功能说明:
        执行 SELECT 查询并返回单行结果。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 连接对象。
        SQL (str): 要执行的 SQL 语句（建议为 SELECT ... LIMIT 1）。
        参数 (Optional[Sequence[Any]]): 参数化占位符对应的值。

    Returns:
        tuple | None:
            - 成功命中：返回一行 tuple。
            - 未命中/失败：返回 None。

    Notes:
        - 用于执行预期只取一行的 SELECT（通常配合 LIMIT 1）；
        - 成功返回 tuple，未命中返回 None；
        - 异常返回 None。
    """
    try:
        if not isinstance(SQL, str) or not SQL.strip():
            return None

        with 连接对象.cursor() as 游标:
            if 参数 is not None:
                游标.execute(SQL, tuple(参数))
            else:
                游标.execute(SQL)
            return 游标.fetchone()

    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import MagicMock

    # 记录发出的 SQL，并模拟返回值。所有示例均在本机运行。
    连接 = MagicMock()
    游标 = 连接.cursor.return_value.__enter__.return_value
    游标.fetchone.return_value = ("春日",)

    # 示例1：读取图书馆样例数据
    print(执行SQL_单行(连接, "SELECT title FROM books WHERE id=%s", [17]))

    # 示例2：查看表、字段和筛选参数
    执行SQL_单行(连接, "SELECT title FROM books WHERE id=%s", [17])
    print(游标.execute.call_args)

    # 示例3：数据库中没有匹配记录
    游标.fetchone.return_value = None
    print(执行SQL_单行(连接, "SELECT title FROM books WHERE id=%s", [17]))

    # 示例4：不合法的表名或空 SQL
    print(执行SQL_单行(连接, ""))

    # 示例5：数据库断线时的返回值
    游标.execute.side_effect = ConnectionError("模拟数据库断线")
    print(执行SQL_单行(连接, "SELECT title FROM books WHERE id=%s", [17]))

    # 示例6：利用查询结果整理图书信息
    游标.execute.side_effect = None
    游标.fetchone.return_value = ("春日",)
    结果 = 执行SQL_单行(连接, "SELECT title FROM books WHERE id=%s", [17])
    print("找到书籍", 结果[0] if 结果 else "没有此书")
