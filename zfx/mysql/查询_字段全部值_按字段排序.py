from __future__ import annotations

import re
from typing import Any, List


def 查询_字段全部值_按字段排序(
    连接对象,
    表名: str,
    目标字段: str,
    排序字段: str,
    是否倒序: bool = False,
) -> List[Any]:
    """按照指定字段排序，查询 MySQL 表中目标字段的全部值。

    功能说明:
        按照指定字段排序，查询 MySQL 表中目标字段的全部值。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 连接对象。
        表名 (str): 要查询的表名（仅允许字母、数字、下划线）。
        目标字段 (str): 要提取的字段名（仅允许字母、数字、下划线）。
        排序字段 (str): 用于排序的字段名（仅允许字母、数字、下划线）。
        是否倒序 (bool): False=升序排列；True=降序排列。

    Returns:
        list:
            - 成功：返回排序后的目标字段值列表。
            - 失败或无数据：返回空列表。

    Notes:
        - 返回目标字段的全部值，并按照指定字段排序；
        - 默认按照排序字段升序排列（ASC）；
        - 是否倒序=True 时，按照排序字段降序排列（DESC）；
        - 只返回目标字段的值列表，不包含排序字段；
        - 若表名/字段名非法、查询失败或发生异常，返回空列表；
        - 游标在函数内部创建并自动释放。
    """
    try:
        # 表名 / 字段名安全校验
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return []
        if not re.fullmatch(r"[A-Za-z0-9_]+", 目标字段):
            return []
        if not re.fullmatch(r"[A-Za-z0-9_]+", 排序字段):
            return []

        排序方向 = "DESC" if 是否倒序 else "ASC"
        sql = (
            f"SELECT `{目标字段}` "
            f"FROM `{表名}` "
            f"ORDER BY `{排序字段}` {排序方向}"
        )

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
    游标.fetchall.return_value = [("春日",), ("夏夜",)]

    # 示例1：读取图书馆样例数据
    print(查询_字段全部值_按字段排序(连接, "books", "title", "copies", 是否倒序=True))

    # 示例2：查看表、字段和筛选参数
    查询_字段全部值_按字段排序(连接, "books", "title", "copies", 是否倒序=True)
    print(游标.execute.call_args)

    # 示例3：数据库中没有匹配记录
    游标.fetchall.return_value = []
    print(查询_字段全部值_按字段排序(连接, "books", "title", "copies", 是否倒序=True))

    # 示例4：不合法的表名或空 SQL
    print(查询_字段全部值_按字段排序(连接, "表 名", "title", "copies", 是否倒序=True))

    # 示例5：数据库断线时的返回值
    游标.execute.side_effect = ConnectionError("模拟数据库断线")
    print(查询_字段全部值_按字段排序(连接, "books", "title", "copies", 是否倒序=True))

    # 示例6：利用查询结果整理图书信息
    游标.execute.side_effect = None
    游标.fetchall.return_value = [("春日",), ("夏夜",)]
    结果 = 查询_字段全部值_按字段排序(连接, "books", "title", "copies", 是否倒序=True)
    print("库存最多的书", 结果[0] if 结果 else "无库存")
