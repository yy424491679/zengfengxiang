import requests


def 取公网IP_Amazon() -> str | None:
    """获取当前出口公网 IP 地址（通过 Amazon 公共接口）。

    功能说明:
        获取当前出口公网 IP 地址（通过 Amazon 公共接口）。

    Returns:
        str | None:
            - 成功时返回出口公网 IP 地址字符串，例如 "203.0.113.15"。
            - 请求失败或发生异常时返回 None。

    Notes:
        访问 Amazon 官方提供的全球公共接口:
            https://checkip.amazonaws.com/
        返回结果为纯文本格式，仅包含当前访问者的出口公网 IP。
        成功时返回去除首尾空白的响应文本，结果取决于本机访问该服务时使用的出口。
        适用于网络诊断、代理检测、出口地址识别等场景。
    """
    url = "https://checkip.amazonaws.com/"
    try:
        响应对象 = requests.get(url, timeout=5)
        if 响应对象.status_code == 200:
            return 响应对象.text.strip()
        return None
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    # 所有响应均在本机生成。
    响应 = Mock(status_code=200, text="192.0.2.8\n")

    # 示例1：打印出口地址
    with patch("requests.get", return_value=响应):
        print(取公网IP_Amazon())

    # 示例2：查看请求使用的超时与网址
    with patch("requests.get", return_value=响应) as 请求:
        取公网IP_Amazon()
        print(请求.call_args)

    # 示例3：服务返回限流状态
    with patch("requests.get", return_value=Mock(status_code=429)):
        print(取公网IP_Amazon())

    # 示例4：网络读取超时
    with patch("requests.get", side_effect=TimeoutError("读取超时")):
        print(取公网IP_Amazon())

    # 示例5：收到空响应体
    with patch("requests.get", return_value=Mock(status_code=200, text="")):
        print(取公网IP_Amazon())

    # 示例6：根据返回数据制作状态摘要
    with patch("requests.get", return_value=响应):
        结果 = 取公网IP_Amazon()
        print({"出口IP": 结果} if 结果 else {"状态": "稍后复查"})
