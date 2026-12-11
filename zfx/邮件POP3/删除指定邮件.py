def 删除指定邮件(服务器对象, 邮件索引):
    """标记一封 POP3 邮件，成功结束会话后由服务器删除。

    功能说明:
        标记一封 POP3 邮件，成功结束会话后由服务器删除。

    Args:
        服务器对象 (poplib.POP3): 已登录的 POP3 连接，可通过 登录(服务器地址, 用户名, 密码) 取得。
        邮件索引 (int): 当前会话中的邮件编号，从 1 开始。

    Returns:
        bool: 服务器接受删除标记时返回 True，编号无效、连接失败等情况返回 False。

    Notes:
        断开连接(服务器对象) 发送 QUIT，成功时才提交删除。异常掉线与成功提交不同。

    Examples:
        >>> from unittest.mock import Mock
        >>> from zfx import 邮件POP3
        >>> 模拟邮箱 = Mock()
        >>> 邮件POP3.删除指定邮件(模拟邮箱, 3)
        True
        >>> 模拟邮箱.dele.assert_called_once_with(3)
    """
    try:
        服务器对象.dele(邮件索引)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 这里构造 POP3 服务器答复，不连接真实邮箱。
    邮箱 = Mock()

    # 示例1：发送会话命令
    print(删除指定邮件(邮箱, 1))

    # 示例2：查看服务器收到的操作
    邮箱.reset_mock()
    删除指定邮件(邮箱, 2)
    print(邮箱.dele.call_args_list)

    # 示例3：拒绝不存在的编号
    邮箱.dele.side_effect = ValueError("无此编号")
    print(删除指定邮件(邮箱, 99))

    # 示例4：服务器拒绝命令
    邮箱.dele.side_effect = OSError("服务器拒绝")
    print(删除指定邮件(邮箱, 2))

    # 示例5：向已断线的会话发送命令
    邮箱.dele.side_effect = ConnectionError()
    print(删除指定邮件(邮箱, 1))

    # 示例6：在模拟邮箱中记录处理结果
    邮箱.dele.side_effect = None
    已标记 = [编号 for 编号 in [1, 3] if 删除指定邮件(邮箱, 编号)]
    if 已标记:
        邮箱.quit()  # 成功退出才会提交本次模拟删除。
    print("提交的标记", 已标记)
