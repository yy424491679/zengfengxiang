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
        - 返回目标字段的全部值，并按照指定字段排序；
        - 默认按照排序字段升序排列（ASC）；
        - 是否倒序=True 时，按照排序字段降序排列（DESC）；
        - 只返回目标字段的值列表，不包含排序字段；
        - 若表名/字段名非法、查询失败或发生异常，返回空列表；
        - 游标在函数内部创建并自动释放。

    参数：
        连接对象: 已建立的 MySQL 连接对象。
        表名 (str): 要查询的表名（仅允许字母、数字、下划线）。
        目标字段 (str): 要提取的字段名（仅允许字母、数字、下划线）。
        排序字段 (str): 用于排序的字段名（仅允许字母、数字、下划线）。
        是否倒序 (bool): False=升序排列；True=降序排列。

    返回值：
        list:
            - 成功：返回排序后的目标字段值列表。
            - 失败或无数据：返回空列表。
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
