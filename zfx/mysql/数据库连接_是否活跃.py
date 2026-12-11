from __future__ import annotations


def 数据库连接_是否活跃(连接对象) -> bool:
    """检查 PyMySQL 数据库连接是否仍处于活跃状态。

    功能说明:
        检查 PyMySQL 数据库连接是否仍处于活跃状态。

    Args:
        连接对象 (pymysql.connections.Connection): PyMySQL 创建的数据库连接对象。
            若为 None，直接返回 False。

    Returns:
        bool:
            - True  : 连接有效，可继续使用。
            - False : 连接无效、已断开或发生异常。

    Notes:
        - 基于 PyMySQL 的 ping() 方法实现连接存活检测；
        - 不自动重连，仅检测当前连接是否可用；
        - 若连接对象为 None、已关闭或网络异常，返回 False；
        - 调用成功即视为连接活跃，并会刷新 MySQL 的 wait_timeout 计时。


        - PyMySQL 中不存在 is_connected() 方法；
        - ping() 会向服务器发送轻量级心跳请求；
        - reconnect=False 表示不尝试自动重连，只做状态检测；
        - 建议在长时间运行的程序中定期调用本函数以保持连接活跃。
    """
    try:
        if not 连接对象:
            return False

        # PyMySQL：ping 成功即代表连接可用
        连接对象.ping(reconnect=False)
        return True

    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    连接 = Mock()

    # 示例1：检查模拟连接
    print(数据库连接_是否活跃(连接))

    # 示例2：核对驱动收到的操作
    数据库连接_是否活跃(连接)
    print(连接.ping.call_args)

    # 示例3：没有连接对象
    print(数据库连接_是否活跃(None))

    # 示例4：驱动拒绝命令
    连接.ping.side_effect = RuntimeError()
    print(数据库连接_是否活跃(连接))

    # 示例5：网络中断
    连接.ping.side_effect = ConnectionError()
    print(数据库连接_是否活跃(连接))

    # 示例6：汇总两项数据库任务的连接状态
    连接.ping.side_effect = [None, OSError("模拟断线")]
    for 名称 in ["书目库", "借阅库"]:
        结果 = 数据库连接_是否活跃(连接)
        print(名称, "完成" if 结果 else "待复查")
