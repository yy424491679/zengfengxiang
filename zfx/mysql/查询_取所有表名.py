from __future__ import annotations

from typing import List


def 查询_取所有表名(
    连接对象,
) -> List[str]:
    """查询并返回当前数据库中的所有表名。

    功能说明:
        查询并返回当前数据库中的所有表名。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 数据库连接对象。

    Returns:
        list[str]:
            - 成功：返回表名列表，例如 ["users", "orders"]。
            - 失败或无表：返回空列表。

    Notes:
        - 执行 SHOW TABLES 查询当前数据库中的所有表；
        - 成功返回表名字符串列表；
        - 查询失败或发生异常时返回空列表；
        - 游标在函数内部创建并自动释放。
    """
    try:
        with 连接对象.cursor() as 游标:
            游标.execute("SHOW TABLES")
            结果 = 游标.fetchall() or []

        # SHOW TABLES 返回 [(table_name,), ...]
        return [行[0] for 行 in 结果]

    except Exception:
        return []


if __name__ == "__main__":
    from unittest.mock import MagicMock

    # 记录发出的 SQL，并模拟返回值。所有示例均在本机运行。
    连接 = MagicMock()
    游标 = 连接.cursor.return_value.__enter__.return_value
    游标.fetchall.return_value = [("books",), ("loans",)]

    # 示例1：读取图书馆样例数据
    print(查询_取所有表名(连接))

    # 示例2：查看表、字段和筛选参数
    查询_取所有表名(连接)
    print(游标.execute.call_args)

    # 示例3：数据库中没有匹配记录
    游标.fetchall.return_value = []
    print(查询_取所有表名(连接))

    # 示例4：空连接不会产生查询结果
    print(查询_取所有表名(None))

    # 示例5：数据库断线时的返回值
    游标.execute.side_effect = ConnectionError("模拟数据库断线")
    print(查询_取所有表名(连接))

    # 示例6：利用查询结果整理图书信息
    游标.execute.side_effect = None
    游标.fetchall.return_value = [("books",), ("loans",)]
    结果 = 查询_取所有表名(连接)
    print("借阅表可用" if "loans" in 结果 else "请检查表名")
