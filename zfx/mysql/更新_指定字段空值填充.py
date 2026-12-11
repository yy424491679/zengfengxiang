from __future__ import annotations

import re
from typing import Any


def 更新_指定字段空值填充(
    连接对象,
    表名: str,
    字段名: str,
    填充数据: Any,
) -> bool:
    """将指定表中某字段的空值（NULL 或空字符串）统一填充为给定值。

    功能说明:
        将指定表中某字段的空值（NULL 或空字符串）统一填充为给定值。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 数据库连接对象。
        表名 (str): 要更新的表名（仅允许字母、数字、下划线）。
        字段名 (str): 要填充空值的字段名（仅允许字母、数字、下划线）。
        填充数据 (Any): 用于填充的值（通过参数化安全传入）。

    Returns:
        bool:
            - True  : 更新执行成功。
            - False : 更新失败或发生异常。

    Notes:
            - 更新条件：字段 IS NULL 或 字段 = ''；
            - 将符合条件的记录统一填充为指定值；
            - 使用参数化查询，避免 SQL 注入；
            - 执行成功返回 True，失败返回 False；
            - 游标在函数内部创建并自动释放。


        ⚠ 风险提示:
            - 本函数不包含额外 WHERE 条件，会影响整张表中该字段的空值记录；
            - 请确保调用前已确认业务逻辑。
    """
    try:
        # 表名 / 字段名安全校验
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return False
        if not re.fullmatch(r"[A-Za-z0-9_]+", 字段名):
            return False

        sql = (
            f"UPDATE `{表名}` "
            f"SET `{字段名}` = %s "
            f"WHERE `{字段名}` IS NULL OR `{字段名}` = ''"
        )

        with 连接对象.cursor() as 游标:
            游标.execute(sql, (填充数据,))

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
    print(更新_指定字段空值填充(连接, "books", "category", "待归类"))

    # 示例2：查看实际的 SQL 与参数
    更新_指定字段空值填充(连接, "books", "category", "待归类")
    print(游标.execute.call_args)

    # 示例3：空表名、字段、条件或 SQL
    print(更新_指定字段空值填充(连接, "books", "", "待归类"))

    # 示例4：数据库拒绝操作
    游标.execute.side_effect = PermissionError("模拟拒绝写入")
    print(更新_指定字段空值填充(连接, "books", "category", "待归类"))

    # 示例5：调用时连接已经断开
    print(更新_指定字段空值填充(None, "books", "category", "待归类"))

    # 示例6：为应用记录提交结果与事务状态
    游标.execute.side_effect = None
    连接.reset_mock()
    已完成 = 更新_指定字段空值填充(连接, "books", "category", "待归类")
    print({"结果": "缺失分类已补齐" if 已完成 else "待复查", "已提交": 连接.commit.called})
