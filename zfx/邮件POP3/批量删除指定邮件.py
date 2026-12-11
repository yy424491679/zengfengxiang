def 批量删除指定邮件(服务器对象, 删除数量):
    """从编号 1 开始依次标记指定数量的 POP3 邮件。

    功能说明:
        从编号 1 开始依次标记指定数量的 POP3 邮件。

    Args:
        服务器对象 (poplib.POP3): 已登录的 POP3 连接，可通过 登录(服务器地址, 用户名, 密码) 取得。
        删除数量 (int): 要处理的封数。超过邮箱邮件数时按实际数量处理。

    Returns:
        int: 返回本次成功设置删除标记的数量。过程中出现错误时，返回错误前已标记的数量。

    Notes:
        调用 断开连接(服务器对象) 并收到服务器对 QUIT 的确认后，标记才正式提交。

    Examples:
        >>> from unittest.mock import Mock
        >>> from zfx import 邮件POP3
        >>> 模拟邮箱 = Mock()
        >>> 模拟邮箱.stat.return_value = (2, 1024)
        >>> 邮件POP3.批量删除指定邮件(模拟邮箱, 5)
        2
    """
    成功删除数量 = 0
    try:
        # 获取邮箱中的总邮件数量
        总邮件数量, _ = 服务器对象.stat()

        # 确保删除数量不超过邮件总数
        删除数量 = min(删除数量, 总邮件数量)

        # 批量删除邮件
        for i in range(1, 删除数量 + 1):
            服务器对象.dele(i)
            成功删除数量 += 1

        return 成功删除数量
    except Exception:
        return 成功删除数量


if __name__ == "__main__":
    from unittest.mock import Mock

    # 这里构造 POP3 服务器答复，不连接真实邮箱。
    邮箱 = Mock()
    邮箱.stat.return_value = (3, 400)

    # 示例1：发送会话命令
    print(批量删除指定邮件(邮箱, 1))

    # 示例2：查看服务器收到的操作
    邮箱.reset_mock()
    批量删除指定邮件(邮箱, 2)
    print(邮箱.dele.call_args_list)

    # 示例3：零封无需删除
    print(批量删除指定邮件(邮箱, 0))

    # 示例4：服务器拒绝命令
    邮箱.dele.side_effect = OSError("服务器拒绝")
    print(批量删除指定邮件(邮箱, 2))

    # 示例5：大于邮箱当前数量
    邮箱.dele.side_effect = None
    print(批量删除指定邮件(邮箱, 20))

    # 示例6：在模拟邮箱中记录处理结果
    邮箱.dele.side_effect = None
    已标记 = 批量删除指定邮件(邮箱, 2)
    if 已标记:
        邮箱.quit()  # 成功退出才会提交本次模拟删除。
    print("提交的标记", 已标记)
