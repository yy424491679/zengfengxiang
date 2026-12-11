def 删除指定邮件(服务器对象, 邮件索引):
    """标记一封 POP3 邮件，成功结束会话后由服务器删除。

    参数：
        服务器对象：已登录的 POP3 连接，可通过 登录(服务器地址, 用户名, 密码) 取得。
        邮件索引：当前会话中的邮件编号，从 1 开始。

    返回值：
        服务器接受删除标记时返回 True，编号无效、连接失败等情况返回 False。

    使用说明：
        断开连接(服务器对象) 发送 QUIT，成功时才提交删除。异常掉线与成功提交不同。

    示例：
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