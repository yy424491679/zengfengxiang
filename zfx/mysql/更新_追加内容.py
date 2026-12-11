from __future__ import annotations

import re
from typing import Any


def 更新_追加内容(
    连接对象,
    表名: str,
    字段名: str,
    新内容: Any,
    条件: str,
) -> bool:
    """在指定表的某个字段中追加内容（不覆盖原有内容）。

    功能说明:
        在指定表的某个字段中追加内容（不覆盖原有内容）。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 数据库连接对象。
        表名 (str): 要更新的表名（仅允许字母、数字、下划线）。
        字段名 (str): 要追加内容的字段名（仅允许字母、数字、下划线）。
        新内容 (Any): 要追加的内容（会作为参数安全传入）。
        条件 (str): SQL WHERE 条件字符串（不包含 WHERE 关键字）。

    Returns:
        bool:
            - True  : 更新执行成功。
            - False : 更新失败或发生异常。

    Notes:
        - 使用 CONCAT + COALESCE 在原字段内容后追加新内容；
        - 若字段原值为 NULL，则视为空字符串；
        - 更新条件使用原生 SQL WHERE 子句；
        - 执行成功返回 True，失败返回 False；
        - 游标在函数内部创建并自动释放。


        - 本函数假定 条件 字符串来自可信代码；
        - 若条件来自外部输入，请自行做好安全控制；
        - 本函数会显式提交事务。
    """
    try:
        # 表名 / 字段名安全校验
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return False
        if not re.fullmatch(r"[A-Za-z0-9_]+", 字段名):
            return False
        if not isinstance(条件, str) or not 条件.strip():
            return False

        sql = (
            f"UPDATE `{表名}` "
            f"SET `{字段名}` = CONCAT(COALESCE(`{字段名}`, ''), %s) "
            f"WHERE {条件}"
        )

        with 连接对象.cursor() as 游标:
            游标.execute(sql, (新内容,))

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
    print(更新_追加内容(连接, "books", "note", "；已复核", "id = 17"))

    # 示例2：查看实际的 SQL 与参数
    更新_追加内容(连接, "books", "note", "；已复核", "id = 17")
    print(游标.execute.call_args)

    # 示例3：空表名、字段、条件或 SQL
    print(更新_追加内容(连接, "books", "note", "备注", ""))

    # 示例4：数据库拒绝操作
    游标.execute.side_effect = PermissionError("模拟拒绝写入")
    print(更新_追加内容(连接, "books", "note", "；已复核", "id = 17"))

    # 示例5：调用时连接已经断开
    print(更新_追加内容(None, "books", "note", "；已复核", "id = 17"))

    # 示例6：为应用记录提交结果与事务状态
    游标.execute.side_effect = None
    连接.reset_mock()
    已完成 = 更新_追加内容(连接, "books", "note", "；已复核", "id = 17")
    print({"结果": "复核标记已追加" if 已完成 else "待复查", "已提交": 连接.commit.called})
