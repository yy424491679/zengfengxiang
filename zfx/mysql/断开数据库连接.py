from __future__ import annotations


def 断开数据库连接(连接对象) -> bool:
    """断开 MySQL 数据库连接。

    功能说明:
        断开 MySQL 数据库连接。

    Args:
        连接对象 (pymysql.connections.Connection): MySQL 数据库连接对象。

    Returns:
        bool:
            - True  : 连接已成功关闭或无需关闭。
            - False : 关闭过程中发生异常。

    Notes:
        - 安全关闭数据库连接对象；
        - 若连接对象为 None 或已关闭，视为成功；
        - 不处理游标（游标由各函数内部自行管理）；
        - 不抛异常、不打印错误。
    """
    try:
        if 连接对象:
            连接对象.close()
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    连接 = Mock()

    # 示例1：检查模拟连接
    print(断开数据库连接(连接))

    # 示例2：核对驱动收到的操作
    断开数据库连接(连接)
    print(连接.close.call_args)

    # 示例3：没有连接对象
    print(断开数据库连接(None))

    # 示例4：驱动拒绝命令
    连接.close.side_effect = RuntimeError()
    print(断开数据库连接(连接))

    # 示例5：网络中断
    连接.close.side_effect = ConnectionError()
    print(断开数据库连接(连接))

    # 示例6：汇总两项数据库任务的连接状态
    连接.close.side_effect = [None, OSError("模拟断线")]
    for 名称 in ["书目库", "借阅库"]:
        结果 = 断开数据库连接(连接)
        print(名称, "完成" if 结果 else "待复查")
