from __future__ import annotations

import re
from typing import Any, Optional, Tuple


def 查询_最后一条记录(
    连接对象,
    表名: str,
) -> Optional[Tuple[Any, ...]]:
    """查询指定 MySQL 表中按 id 倒序的最后一条记录。

    功能说明:
        查询指定 MySQL 表中按 id 倒序的最后一条记录。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 连接对象。
        表名 (str): 要查询的表名（仅允许字母、数字、下划线）。

    Returns:
        tuple | None:
            - 成功：返回最后一条记录（tuple）。
            - 失败或无数据：返回 None。

    Notes:
        - 按 id 字段倒序排序，取第一条记录；
        - 适用于表中存在自增主键 id 的常见结构；
        - 若表为空、表名非法或查询失败，返回 None；
        - 游标在函数内部创建并自动释放。


        - 本函数假设表中存在名为 `id` 的可排序字段；
        - 若表无 id 字段或需要按其他字段排序，
          请使用更通用的排序查询函数（例如按时间字段）。
    """
    try:
        # 表名安全校验
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return None

        sql = f"SELECT * FROM `{表名}` ORDER BY `id` DESC LIMIT 1"

        with 连接对象.cursor() as 游标:
            游标.execute(sql)
            return 游标.fetchone()

    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import MagicMock

    # 记录发出的 SQL，并模拟返回值。所有示例均在本机运行。
    连接 = MagicMock()
    游标 = 连接.cursor.return_value.__enter__.return_value
    游标.fetchone.return_value = (29, "夏夜")

    # 示例1：读取图书馆样例数据
    print(查询_最后一条记录(连接, "books"))

    # 示例2：查看表、字段和筛选参数
    查询_最后一条记录(连接, "books")
    print(游标.execute.call_args)

    # 示例3：数据库中没有匹配记录
    游标.fetchone.return_value = None
    print(查询_最后一条记录(连接, "books"))

    # 示例4：不合法的表名或空 SQL
    print(查询_最后一条记录(连接, "表 名"))

    # 示例5：数据库断线时的返回值
    游标.execute.side_effect = ConnectionError("模拟数据库断线")
    print(查询_最后一条记录(连接, "books"))

    # 示例6：利用查询结果整理图书信息
    游标.execute.side_effect = None
    游标.fetchone.return_value = (29, "夏夜")
    结果 = 查询_最后一条记录(连接, "books")
    print("最新加入的图书", 结果[1] if 结果 else "暂无记录")
