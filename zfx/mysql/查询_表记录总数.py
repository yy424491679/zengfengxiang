from __future__ import annotations

import re
from typing import Optional


def 查询_表记录总数(
    连接对象,
    表名: str,
) -> Optional[int]:
    """查询指定 MySQL 表中的记录总数。

    功能说明:
        查询指定 MySQL 表中的记录总数。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 连接对象。
        表名 (str): 要查询的表名（仅允许字母、数字、下划线）。

    Returns:
        int | None:
            - 成功：返回记录总数。
            - 失败：返回 None。

    Notes:
        - 返回指定表的记录数量；
        - 若表不存在、查询失败或发生异常，返回 None；
        - 游标在函数内部创建并自动释放；
        - 不打印、不抛异常，适合作为底层工具函数。
    """
    try:
        # 表名安全校验，防止 SQL 注入
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return None

        with 连接对象.cursor() as 游标:
            游标.execute(f"SELECT COUNT(*) FROM `{表名}`")
            结果 = 游标.fetchone()

            if not 结果:
                return None

            return int(结果[0])

    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import MagicMock

    # 记录发出的 SQL，并模拟返回值。所有示例均在本机运行。
    连接 = MagicMock()
    游标 = 连接.cursor.return_value.__enter__.return_value
    游标.fetchone.return_value = (12,)

    # 示例1：读取图书馆样例数据
    print(查询_表记录总数(连接, "books"))

    # 示例2：查看表、字段和筛选参数
    查询_表记录总数(连接, "books")
    print(游标.execute.call_args)

    # 示例3：数据库中没有匹配记录
    游标.fetchone.return_value = (0,)
    print(查询_表记录总数(连接, "books"))

    # 示例4：不合法的表名或空 SQL
    print(查询_表记录总数(连接, "表 名"))

    # 示例5：数据库断线时的返回值
    游标.execute.side_effect = ConnectionError("模拟数据库断线")
    print(查询_表记录总数(连接, "books"))

    # 示例6：利用查询结果整理图书信息
    游标.execute.side_effect = None
    游标.fetchone.return_value = (12,)
    结果 = 查询_表记录总数(连接, "books")
    print("每页 5 条，共", (结果 + 4) // 5 if 结果 is not None else 0, "页")
