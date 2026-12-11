from __future__ import annotations

import re


def 更新_清空数据表(
    连接对象,
    表名: str,
) -> bool:
    """清空指定 MySQL 表中的所有数据（TRUNCATE TABLE）。

    功能说明:
        清空指定 MySQL 表中的所有数据（TRUNCATE TABLE）。

    Args:
        连接对象 (pymysql.connections.Connection): 已建立的 MySQL 数据库连接对象。
        表名 (str): 要清空的表名（仅允许字母、数字、下划线）。

    Returns:
        bool:
            - True  : 表清空成功。
            - False : 操作失败或发生异常。

    Notes:
            - 使用 TRUNCATE TABLE 语句清空整张表的数据；
            - 会重置自增主键（AUTO_INCREMENT）；
            - 不可回滚（在大多数 MySQL 配置下）；
            - 执行成功返回 True，失败返回 False；
            - 游标在函数内部创建并自动释放。


        ⚠ 风险提示:
            - 本函数会永久删除整张表的所有数据；
            - 调用前请务必确认业务逻辑无误。
    """
    try:
        # 表名安全校验
        if not re.fullmatch(r"[A-Za-z0-9_]+", 表名):
            return False

        sql = f"TRUNCATE TABLE `{表名}`"

        with 连接对象.cursor() as 游标:
            游标.execute(sql)

        # TRUNCATE 在 MySQL 中通常会隐式提交，但这里显式 commit 保持语义统一
        连接对象.commit()
        return True

    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import MagicMock

    # 记录发出的 SQL，并模拟返回值。所有示例均在本机运行。
    连接 = MagicMock()
    游标 = 连接.cursor.return_value.__enter__.return_value
    游标.rowcount = 1

    # 示例1：向模拟数据库提交一次操作
    print(更新_清空数据表(连接, "staging"))

    # 示例2：查看实际的 SQL 与参数
    更新_清空数据表(连接, "staging")
    print(游标.execute.call_args)

    # 示例3：空表名、字段、条件或 SQL
    print(更新_清空数据表(连接, ""))

    # 示例4：数据库拒绝操作
    游标.execute.side_effect = PermissionError("模拟拒绝写入")
    print(更新_清空数据表(连接, "staging"))

    # 示例5：调用时连接已经断开
    print(更新_清空数据表(None, "staging"))

    # 示例6：为应用记录提交结果与事务状态
    游标.execute.side_effect = None
    连接.reset_mock()
    已完成 = 更新_清空数据表(连接, "staging")
    print({"结果": "临时导入表已清空" if 已完成 else "待复查", "已提交": 连接.commit.called})
