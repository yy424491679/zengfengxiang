from __future__ import annotations

import re
from typing import Any, Mapping


def 更新_SQL语句条件(
    连接对象,
    表名: str,
    值字典: Mapping[str, Any],
    条件: str,
) -> bool:
    """根据值字典与 WHERE 条件更新指定表的数据。

    功能说明:
        根据值字典与 WHERE 条件更新指定表的数据。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 连接对象。
        表名 (str): 要更新的表名（仅允许字母、数字、下划线）。
        值字典 (Mapping[str, Any]): 需要更新的列和值映射，例如 {"name": "John", "age": 20}。
        条件 (str): WHERE 条件字符串，例如 "id = 1"。

    Returns:
        bool:
            - True  : 更新已提交，即使匹配行数为零也返回 True。
            - False : 参数非法、执行失败或提交失败。函数不会自动回滚。

    Notes:
        - 将 值字典 转换为 UPDATE 的 SET 子句（参数化 %s）；
        - 条件为原生 SQL WHERE 字符串（不包含 WHERE 关键字）；
        - 执行成功返回 True，失败返回 False；
        - 游标在函数内部创建并自动释放，并显式 commit。


        - 只有值字典中的值会绑定到占位符。条件是完整的 SQL 表达式，直接拼入语句，
          请使用可信的固定条件，例如 "id = 1"。此参数没有独立的占位符绑定值。
        - 表名与列名属于 SQL 标识符，无法参数化，因此本函数会进行白名单校验。
    """
    try:
        # 基本校验
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return False
        if not isinstance(条件, str) or not 条件.strip():
            return False
        if not 值字典:
            return False

        # 校验字段名
        for 列名 in 值字典.keys():
            if not isinstance(列名, str) or not re.fullmatch(r"[A-Za-z0-9_]+", 列名):
                return False

        # 生成 SET 子句：`col`=%s, `col2`=%s ...
        set_clause = ", ".join([f"`{列名}` = %s" for 列名 in 值字典.keys()])

        sql = f"UPDATE `{表名}` SET {set_clause} WHERE {条件}"

        with 连接对象.cursor() as 游标:
            游标.execute(sql, tuple(值字典.values()))

        连接对象.commit()
        return True

    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import MagicMock

    # 记录发出的 SQL，并模拟返回值。所有示例均在本机运行。
    连接 = MagicMock()
    游标 = 连接.cursor.return_value.__enter__.return_value
    游标.rowcount = 1

    # 示例1：向模拟数据库提交一次操作
    print(更新_SQL语句条件(连接, "books", {"copies": 2}, "id = 17"))

    # 示例2：查看实际的 SQL 与参数
    更新_SQL语句条件(连接, "books", {"copies": 2}, "id = 17")
    print(游标.execute.call_args)

    # 示例3：空表名、字段、条件或 SQL
    print(更新_SQL语句条件(连接, "books", {}, "id = 17"))

    # 示例4：数据库拒绝操作
    游标.execute.side_effect = PermissionError("模拟拒绝写入")
    print(更新_SQL语句条件(连接, "books", {"copies": 2}, "id = 17"))

    # 示例5：调用时连接已经断开
    print(更新_SQL语句条件(None, "books", {"copies": 2}, "id = 17"))

    # 示例6：为应用记录提交结果与事务状态
    游标.execute.side_effect = None
    连接.reset_mock()
    已完成 = 更新_SQL语句条件(连接, "books", {"copies": 2}, "id = 17")
    print({"结果": "库存已调整" if 已完成 else "待复查", "已提交": 连接.commit.called})
