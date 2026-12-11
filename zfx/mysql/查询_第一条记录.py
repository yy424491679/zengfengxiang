from __future__ import annotations

import re
from typing import Any, Optional, Tuple


def 查询_第一条记录(
    连接对象,
    表名: str,
) -> Optional[Tuple[Any, ...]]:
    """查询指定 MySQL 表中的第一条记录。

    功能说明:
        查询指定 MySQL 表中的第一条记录。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 连接对象。
        表名 (str): 要查询的表名（仅允许字母、数字、下划线）。

    Returns:
        tuple | None:
            - 成功：返回第一条记录（tuple）。
            - 失败或无数据：返回 None。

    Notes:
        - 从指定表中取出第一条记录（无排序条件）；
        - 若表为空、查询失败或发生异常，返回 None；
        - 游标在函数内部创建并自动释放；
        - 不打印、不抛异常，适合作为底层工具函数。
    """
    try:
        # 表名安全校验
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return None

        with 连接对象.cursor() as 游标:
            游标.execute(f"SELECT * FROM `{表名}` LIMIT 1")
            return 游标.fetchone()

    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import MagicMock

    # 记录发出的 SQL，并模拟返回值。所有示例均在本机运行。
    连接 = MagicMock()
    游标 = 连接.cursor.return_value.__enter__.return_value
    游标.fetchone.return_value = (17, "春日")

    # 示例1：读取图书馆样例数据
    print(查询_第一条记录(连接, "books"))

    # 示例2：查看表、字段和筛选参数
    查询_第一条记录(连接, "books")
    print(游标.execute.call_args)

    # 示例3：数据库中没有匹配记录
    游标.fetchone.return_value = None
    print(查询_第一条记录(连接, "books"))

    # 示例4：不合法的表名或空 SQL
    print(查询_第一条记录(连接, "表 名"))

    # 示例5：数据库断线时的返回值
    游标.execute.side_effect = ConnectionError("模拟数据库断线")
    print(查询_第一条记录(连接, "books"))

    # 示例6：利用查询结果整理图书信息
    游标.execute.side_effect = None
    游标.fetchone.return_value = (17, "春日")
    结果 = 查询_第一条记录(连接, "books")
    print({"编号": 结果[0], "书名": 结果[1]} if 结果 else "暂无图书")
