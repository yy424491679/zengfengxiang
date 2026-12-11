from __future__ import annotations

import re
from typing import Any, List


def 查询_字段全部值(
    连接对象,
    表名: str,
    字段名: str,
) -> List[Any]:
    """查询指定 MySQL 表中某个字段的全部值。

    功能说明:
        查询指定 MySQL 表中某个字段的全部值。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 连接对象。
        表名 (str): 要查询的表名（仅允许字母、数字、下划线）。
        字段名 (str): 要提取的字段名（仅允许字母、数字、下划线）。

    Returns:
        list:
            - 成功：返回字段值列表，例如 ["a", "b", "c"]。
            - 失败或无数据：返回空列表。

    Notes:
        - 执行 SELECT 字段 FROM 表 的查询；
        - 返回该字段的所有值组成的列表；
        - 若表名/字段名非法、查询失败或发生异常，返回空列表；
        - 游标在函数内部创建并自动释放。
    """
    try:
        # 表名 / 字段名安全校验
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return []
        if not re.fullmatch(r"[A-Za-z0-9_]+", 字段名):
            return []

        sql = f"SELECT `{字段名}` FROM `{表名}`"

        with 连接对象.cursor() as 游标:
            游标.execute(sql)
            结果 = 游标.fetchall() or []

        # fetchall 返回 [(value,), ...]
        return [行[0] for 行 in 结果]

    except Exception:
        return []


if __name__ == "__main__":
    from unittest.mock import MagicMock

    # 记录发出的 SQL，并模拟返回值。所有示例均在本机运行。
    连接 = MagicMock()
    游标 = 连接.cursor.return_value.__enter__.return_value
    游标.fetchall.return_value = [("文学",), ("文学",), ("科学",)]

    # 示例1：读取图书馆样例数据
    print(查询_字段全部值(连接, "books", "category"))

    # 示例2：查看表、字段和筛选参数
    查询_字段全部值(连接, "books", "category")
    print(游标.execute.call_args)

    # 示例3：数据库中没有匹配记录
    游标.fetchall.return_value = []
    print(查询_字段全部值(连接, "books", "category"))

    # 示例4：不合法的表名或空 SQL
    print(查询_字段全部值(连接, "表 名", "category"))

    # 示例5：数据库断线时的返回值
    游标.execute.side_effect = ConnectionError("模拟数据库断线")
    print(查询_字段全部值(连接, "books", "category"))

    # 示例6：利用查询结果整理图书信息
    游标.execute.side_effect = None
    游标.fetchall.return_value = [("文学",), ("文学",), ("科学",)]
    结果 = 查询_字段全部值(连接, "books", "category")
    from collections import Counter
    print("分类统计", Counter(结果))
