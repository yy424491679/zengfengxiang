from __future__ import annotations

from typing import Any, Optional, Sequence


def 执行SQL_写入(
    连接对象,
    SQL: str,
    参数: Optional[Sequence[Any]] = None,
    *,
    失败回滚: bool = True,
) -> bool:
    """执行写入类 SQL（UPDATE/INSERT/DELETE/TRUNCATE 等）。

    功能说明:
        执行写入类 SQL（UPDATE/INSERT/DELETE/TRUNCATE 等）。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 连接对象。
        SQL (str): 写入类 SQL 语句。
        参数 (Optional[Sequence[Any]]): 参数化占位符对应的值。
        失败回滚 (bool): 失败时是否 rollback。

    Returns:
        bool:
            - True  : 执行成功并已提交。
            - False : 执行失败（可已回滚）。

    Notes:
        - 执行写入类 SQL；
        - 成功 commit 并返回 True；
        - 失败可选 rollback 并返回 False；
        - 不打印、不抛异常。
    """
    try:
        if not isinstance(SQL, str) or not SQL.strip():
            return False

        with 连接对象.cursor() as 游标:
            if 参数 is not None:
                游标.execute(SQL, tuple(参数))
            else:
                游标.execute(SQL)

        连接对象.commit()
        return True

    except Exception:
        if 失败回滚:
            try:
                连接对象.rollback()
            except Exception:
                pass
        return False


if __name__ == "__main__":
    from unittest.mock import MagicMock

    # 记录发出的 SQL，并模拟返回值。所有示例均在本机运行。
    连接 = MagicMock()
    游标 = 连接.cursor.return_value.__enter__.return_value
    游标.rowcount = 1

    # 示例1：向模拟数据库提交一次操作
    print(执行SQL_写入(连接, "UPDATE books SET copies=%s WHERE id=%s", [2, 17]))

    # 示例2：查看实际的 SQL 与参数
    执行SQL_写入(连接, "UPDATE books SET copies=%s WHERE id=%s", [2, 17])
    print(游标.execute.call_args)

    # 示例3：空表名、字段、条件或 SQL
    print(执行SQL_写入(连接, ""))

    # 示例4：数据库拒绝操作
    游标.execute.side_effect = PermissionError("模拟拒绝写入")
    print(执行SQL_写入(连接, "UPDATE books SET copies=%s WHERE id=%s", [2, 17]))

    # 示例5：调用时连接已经断开
    print(执行SQL_写入(None, "UPDATE books SET copies=%s WHERE id=%s", [2, 17]))

    # 示例6：为应用记录提交结果与事务状态
    游标.execute.side_effect = None
    连接.reset_mock()
    已完成 = 执行SQL_写入(连接, "UPDATE books SET copies=%s WHERE id=%s", [2, 17])
    print({"结果": "库存已同步" if 已完成 else "待复查", "已提交": 连接.commit.called})
