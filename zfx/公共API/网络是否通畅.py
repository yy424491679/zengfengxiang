import socket


def 网络是否通畅(测试地址: str = "8.8.8.8", 端口: int = 53, 超时秒: float = 3.0) -> bool:
    """
    功能说明:
        检查当前网络是否通畅（通过尝试连接公共 DNS 服务器）。

    使用说明：
        尝试建立到指定 IP 地址与端口的 TCP 连接，以判断网络连通性。
        默认使用 Google 公共 DNS (8.8.8.8:53)。
        返回值只反映本次测试中指定主机和端口能否建立 TCP 连接。
        超时、名称解析失败、目标服务拒绝连接等情况均返回 False。

    参数
        测试地址 (str，可选):
            要测试的目标 IP 地址。
            常用:
                - 8.8.8.8  (Google DNS，全球通用)
                - 114.114.114.114 (中国大陆 DNS)
            默认为 "8.8.8.8"。
        端口 (int，可选):
            目标端口号，DNS 服务使用 53。
        超时秒 (float, optional):
            连接超时时间（秒）。

    返回值
        bool:
            - True: 网络通畅。
            - False: 网络不通或超时。
    """
    try:
        with socket.create_connection((测试地址, 端口), timeout=超时秒):
            return True
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import MagicMock, patch

    # 模拟 TCP 连接，所有端口都只作演示。
    通道 = MagicMock()

    # 示例1：检查默认地址
    with patch("socket.create_connection", return_value=通道):
        print(网络是否通畅())

    # 示例2：指定域名与 HTTPS 端口
    with patch("socket.create_connection", return_value=通道):
        print(网络是否通畅("example.org", 443))

    # 示例3：使用较短的超时
    with patch("socket.create_connection", return_value=通道) as 连接:
        网络是否通畅("example.org", 80, 0.5)
        print(连接.call_args)

    # 示例4：连接被拒绝
    with patch("socket.create_connection", side_effect=ConnectionRefusedError()):
        print(网络是否通畅("localhost", 8080))

    # 示例5：连接超时
    with patch("socket.create_connection", side_effect=TimeoutError()):
        print(网络是否通畅("192.0.2.5", 443))

    # 示例6：从两项服务生成可用性报告
    with patch("socket.create_connection", side_effect=[通道, TimeoutError()]):
        for 名称, 端口号 in [("网页", 443), ("邮件", 993)]:
            可用 = 网络是否通畅("example.org", 端口号, 1)
            print(名称, "可用" if 可用 else "未连通")
