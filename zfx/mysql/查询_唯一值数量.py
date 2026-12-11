from __future__ import annotations

import re
from typing import Optional


def 查询_唯一值数量(
    连接对象,
    表名: str,
    字段名: str,
) -> Optional[int]:
    """查询指定 MySQL 表中某字段的唯一值数量。

    功能说明:
        查询指定 MySQL 表中某字段的唯一值数量。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 连接对象。
        表名 (str): 要查询的表名（仅允许字母、数字、下划线）。
        字段名 (str): 要统计唯一值数量的字段名（仅允许字母、数字、下划线）。

    Returns:
        int | None:
            - 成功：返回唯一值数量（>= 0）。
            - 失败：返回 None。

    Notes:
        - 执行 COUNT(DISTINCT 字段名) 统计唯一值数量；
        - 成功返回唯一值数量（可能为 0）；
        - 表名/字段名非法、查询失败或发生异常时返回 None；
        - 游标在函数内部创建并自动释放。
    """
    try:
        # 表名 / 字段名安全校验
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return None
        if not re.fullmatch(r"[A-Za-z0-9_]+", 字段名):
            return None

        sql = f"SELECT COUNT(DISTINCT `{字段名}`) FROM `{表名}`"

        with 连接对象.cursor() as 游标:
            游标.execute(sql)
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
    游标.fetchone.return_value = (3,)

    # 示例1：读取图书馆样例数据
    print(查询_唯一值数量(连接, "books", "category"))

    # 示例2：查看表、字段和筛选参数
    查询_唯一值数量(连接, "books", "category")
    print(游标.execute.call_args)

    # 示例3：数据库中没有匹配记录
    游标.fetchone.return_value = (0,)
    print(查询_唯一值数量(连接, "books", "category"))

    # 示例4：不合法的表名或空 SQL
    print(查询_唯一值数量(连接, "表 名", "category"))

    # 示例5：数据库断线时的返回值
    游标.execute.side_effect = ConnectionError("模拟数据库断线")
    print(查询_唯一值数量(连接, "books", "category"))

    # 示例6：利用查询结果整理图书信息
    游标.execute.side_effect = None
    游标.fetchone.return_value = (3,)
    结果 = 查询_唯一值数量(连接, "books", "category")
    print("图书分类数", 结果 if 结果 is not None else "待核实")
