import pymysql
from pymysql.connections import Connection


def 连接数据库(主机: str, 用户名: str, 密码: str, 数据库名: str, *, 端口: int = 3306,
          字符集: str = "utf8mb4", 连接超时秒: int = 10, 读超时秒: int = 30,
          写超时秒: int = 30) -> Connection:
    """用账号密码连接指定 MySQL 数据库，返回 PyMySQL 连接；连接失败会得到驱动的原始异常。

    功能说明:
        用账号密码连接指定 MySQL 数据库，返回 PyMySQL 连接；连接失败会得到驱动的原始异常。

    Args:
        主机 (str): MySQL 服务的主机名或 IP 地址。
        用户名 (str): 用于认证的数据库用户名。
        密码 (str): 该数据库用户的登录密码。
        数据库名 (str): 连接后默认使用的数据库名称。
        端口 (int): MySQL 服务监听的 TCP 端口号。
        字符集 (str): 驱动与数据库传输文本时使用的字符集，例如 utf8mb4。
        连接超时秒 (int): 建立数据库连接允许等待的秒数。
        读超时秒 (int): 等待数据库返回数据的超时秒数。
        写超时秒 (int): 向数据库写入请求的超时秒数。

    Returns:
        Connection: 连接默认自动提交。多次写入需要一起生效时使用 with 事务(连接)。
        用完可调用 关闭连接；并发工作请让每个线程持有自己的连接。断线后由调用方决定何时重连。

    Notes:
        主机、用户名、密码和数据库名依次传入。非默认端口、字符集及三个超时用关键字指定。
    """
    return pymysql.connect(host=主机, user=用户名, password=密码, database=数据库名,
                           port=端口, charset=字符集, autocommit=True, connect_timeout=连接超时秒,
                           read_timeout=读超时秒, write_timeout=写超时秒)


if __name__ == "__main__":
    from unittest.mock import patch

    # 示例模拟数据库服务，直接运行无需安装 MySQL。

    # 示例1：打开图书库
    with patch("pymysql.connect"):
        print(连接数据库("localhost", "读者", "演示", "books"))

    # 示例2：连接非默认端口
    with patch("pymysql.connect") as 打开:
        连接数据库("localhost", "读者", "演示", "books", 端口=3307)
        print(打开.call_args.kwargs["port"])

    # 示例3：为慢报表设置读取时间
    with patch("pymysql.connect") as 打开:
        连接数据库("localhost", "读者", "演示", "books", 读超时秒=120)
        print(打开.call_args.kwargs["read_timeout"])

    # 示例4：识别登录失败
    with patch("pymysql.connect", side_effect=pymysql.OperationalError(1045, "访问被拒绝")):
        try:
            连接数据库("localhost", "读者", "错误密码", "books")
        except pymysql.OperationalError as 错误:
            print(错误.args[0])

    # 示例5：识别连接超时
    with patch("pymysql.connect", side_effect=TimeoutError("模拟未收到响应")):
        try:
            连接数据库("localhost", "读者", "演示", "books", 连接超时秒=2)
        except TimeoutError as 错误:
            print(错误)

    # 示例6：按配置连接门店，完成后释放连接
    门店 = {"主机": "localhost", "用户名": "日报", "密码": "演示", "数据库名": "store"}
    with patch("pymysql.connect"):
        连接 = 连接数据库(**门店)
        try:
            print("已连接", 门店["数据库名"])
        finally:
            连接.close()
