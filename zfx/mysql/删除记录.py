from __future__ import annotations

import re


def 删除记录(
    连接对象,
    表名: str,
    条件: str,
) -> bool:
    """从指定表中删除符合条件的记录。

    功能说明:
        从指定表中删除符合条件的记录。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 数据库连接对象。
        表名 (str): 要操作的表名（仅允许字母、数字、下划线）。
        条件 (str): 原生 SQL WHERE 条件字符串，例如：
            - "id = 5"
            - "price < 10 AND region = 'US'"
            - "updated_at < '2025-01-01'"

    Returns:
        bool:
            - True  : 至少删除了一条记录。
            - False : 未删除任何记录、参数非法或发生异常。

    Notes:
            - 使用 DELETE FROM ... WHERE ... 删除记录；
            - 条件为原生 SQL WHERE 子句（不包含 WHERE 关键字）；
            - 至少删除一条记录才返回 True；
            - 未命中任何记录或发生异常返回 False；
            - 游标在函数内部创建并自动释放。


        ⚠ 风险提示:
            - 若 条件 为 "1=1"，将删除整张表的数据；
            - 请确保 条件 来自可信代码。
    """
    try:
        # 基本校验
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return False
        if not isinstance(条件, str) or not 条件.strip():
            return False

        sql = f"DELETE FROM `{表名}` WHERE {条件}"

        with 连接对象.cursor() as 游标:
            游标.execute(sql)
            影响行数 = 游标.rowcount

        连接对象.commit()
        return 影响行数 > 0

    except Exception:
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
    print(删除记录(连接, "loans", "id = 17"))

    # 示例2：查看实际的 SQL 与参数
    删除记录(连接, "loans", "id = 17")
    print(游标.execute.call_args)

    # 示例3：空表名、字段、条件或 SQL
    print(删除记录(连接, "loans", ""))

    # 示例4：数据库拒绝操作
    游标.execute.side_effect = PermissionError("模拟拒绝写入")
    print(删除记录(连接, "loans", "id = 17"))

    # 示例5：调用时连接已经断开
    print(删除记录(None, "loans", "id = 17"))

    # 示例6：为应用记录提交结果与事务状态
    游标.execute.side_effect = None
    连接.reset_mock()
    已完成 = 删除记录(连接, "loans", "id = 17")
    print({"结果": "借阅记录已移除" if 已完成 else "待复查", "已提交": 连接.commit.called})
