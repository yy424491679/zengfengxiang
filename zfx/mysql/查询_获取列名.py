from __future__ import annotations

import re
from typing import List


def 查询_获取列名(
    连接对象,
    表名: str,
) -> List[str]:
    """获取指定 MySQL 表的所有列名。

    功能说明:
        获取指定 MySQL 表的所有列名。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 连接对象。
        表名 (str): 要查询的表名（仅允许字母、数字、下划线）。

    Returns:
        list[str]:
            - 成功：返回列名列表，例如 ["id", "name", "created_at"]。
            - 失败：返回空列表。

    Notes:
        - 通过 DESCRIBE 语句获取表的字段列表；
        - 成功返回列名字符串列表；
        - 查询失败、表不存在或异常时返回空列表；
        - 游标在函数内部创建并自动释放。
    """
    try:
        # 表名安全校验
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return []

        with 连接对象.cursor() as 游标:
            游标.execute(f"DESCRIBE `{表名}`")
            结果 = 游标.fetchall() or []

        # DESCRIBE 第一列固定为字段名
        return [行[0] for 行 in 结果]

    except Exception:
        return []


if __name__ == "__main__":
    from unittest.mock import MagicMock

    # 记录发出的 SQL，并模拟返回值。所有示例均在本机运行。
    连接 = MagicMock()
    游标 = 连接.cursor.return_value.__enter__.return_value
    游标.fetchall.return_value = [("id", "int"), ("title", "varchar(80)")]

    # 示例1：读取图书馆样例数据
    print(查询_获取列名(连接, "books"))

    # 示例2：查看表、字段和筛选参数
    查询_获取列名(连接, "books")
    print(游标.execute.call_args)

    # 示例3：数据库中没有匹配记录
    游标.fetchall.return_value = []
    print(查询_获取列名(连接, "books"))

    # 示例4：不合法的表名或空 SQL
    print(查询_获取列名(连接, "表 名"))

    # 示例5：数据库断线时的返回值
    游标.execute.side_effect = ConnectionError("模拟数据库断线")
    print(查询_获取列名(连接, "books"))

    # 示例6：利用查询结果整理图书信息
    游标.execute.side_effect = None
    游标.fetchall.return_value = [("id", "int"), ("title", "varchar(80)")]
    结果 = 查询_获取列名(连接, "books")
    print("可以展示书目" if {"id", "title"}.issubset(结果) else "缺少字段")
