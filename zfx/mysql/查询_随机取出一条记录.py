from __future__ import annotations

import random
import re
from typing import Any, Optional, Tuple


def 查询_随机取出一条记录(
    连接对象,
    表名: str,
) -> Optional[Tuple[Any, ...]]:
    """从指定 MySQL 表中随机取出一条记录。

    功能说明:
        从指定 MySQL 表中随机取出一条记录。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 连接对象。
        表名 (str): 要查询的表名（仅允许字母、数字、下划线）。

    Returns:
        tuple | None:
            - 成功：返回一条记录（tuple）。
            - 失败或无数据：返回 None。

    Notes:
        - 从表中随机选取一条记录并返回；
        - 若表为空、查询失败或发生异常，返回 None；
        - 游标在函数内部创建并自动释放；
        - 不打印、不抛异常，适合作为底层工具函数。
    """
    try:
        # 简单校验表名，防止 SQL 注入
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return None

        with 连接对象.cursor() as 游标:
            # 1. 获取总记录数
            游标.execute(f"SELECT COUNT(*) FROM `{表名}`")
            总记录数 = 游标.fetchone()[0]

            if not 总记录数 or 总记录数 <= 0:
                return None

            # 2. 生成随机偏移量
            随机偏移量 = random.randint(0, 总记录数 - 1)

            # 3. 按偏移量取一条
            游标.execute(
                f"SELECT * FROM `{表名}` LIMIT 1 OFFSET %s",
                (随机偏移量,),
            )
            return 游标.fetchone()

    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import MagicMock

    # 记录发出的 SQL，并模拟返回值。所有示例均在本机运行。
    连接 = MagicMock()
    游标 = 连接.cursor.return_value.__enter__.return_value

    # 示例1：从非空表抽一条
    游标.fetchone.side_effect = [(3,), (11, "春日")]
    print(查询_随机取出一条记录(连接, "books"))

    # 示例2：只有一条候选
    游标.fetchone.side_effect = [(1,), (17, "夏夜")]
    print(查询_随机取出一条记录(连接, "books"))

    # 示例3：没有记录
    游标.fetchone.side_effect = [(0,)]
    print(查询_随机取出一条记录(连接, "books"))

    # 示例4：表名不合法
    print(查询_随机取出一条记录(连接, "表 名"))

    # 示例5：连接异常
    print(查询_随机取出一条记录(None, "books"))

    # 示例6：生成今日阅读推荐
    游标.fetchone.side_effect = [(2,), (15, "山河")]
    图书 = 查询_随机取出一条记录(连接, "books")
    print("今日推荐", 图书[1] if 图书 else "等待图书入库")
