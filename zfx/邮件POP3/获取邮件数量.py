def 获取邮件数量(服务器对象):
    """获取邮箱中的邮件数量。

    功能说明:
        获取邮箱中的邮件数量。

    Args:
        服务器对象 (poplib.POP3): 已经连接并登录的 POP3 服务器对象。

    Returns:
        int | Literal[False]: 邮箱内的邮件数量，空邮箱为 0；获取失败时返回 False。

    Notes:
        - 此函数返回邮箱中的邮件总数，如果发生异常，则返回 False。

    Examples:
        from zfx import 邮件POP3 as zfx_pop3

        邮件服务器 = zfx_pop3.登录('pop.服务器.com', '用户名', '密码')
        邮件数量 = zfx_pop3.获取邮件数量(邮件服务器)
        if 邮件数量 is not False:
            print(f"邮箱中共有 {邮件数量} 封邮件")
        else:
            print("获取邮件数量失败")
    """
    try:
        # 获取邮箱中的邮件数量和总大小
        邮件数量, _ = 服务器对象.stat()
        return 邮件数量  # 返回邮件数量
    except Exception:
        return False  # 捕获异常并返回 False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 这里构造 POP3 服务器答复，不连接真实邮箱。
    邮箱 = Mock()

    # 示例1：普通邮箱
    邮箱.stat.return_value = (2, 2048)
    print(获取邮件数量(邮箱))

    # 示例2：空邮箱
    邮箱.stat.return_value = (0, 0)
    print(获取邮件数量(邮箱))

    # 示例3：区分两个统计指标
    邮箱.stat.return_value = (1, 16384)
    print(获取邮件数量(邮箱))

    # 示例4：未建立连接
    print(获取邮件数量(None))

    # 示例5：服务器拒绝统计
    邮箱.stat.side_effect = OSError("未登录")
    print(获取邮件数量(邮箱))

    # 示例6：制作容量巡检摘要
    邮箱.stat.side_effect = [(12, 8192), (75, 1048576)]
    for 名称 in ["收件邮箱", "通知邮箱"]:
        数值 = 获取邮件数量(邮箱)
        if 数值 is not False:
            print(名称, 数值, "封邮件")
