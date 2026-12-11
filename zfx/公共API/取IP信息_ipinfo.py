import requests


def 取IP信息_ipinfo() -> dict | None:
    """获取当前出口公网 IP 及地理位置信息（通过 ipinfo.io 接口）。

    功能说明:
        获取当前出口公网 IP 及地理位置信息（通过 ipinfo.io 接口）。

    Returns:
        dict | None:
            - 成功时返回包含出口 IP 与地理信息的字典。
            - 失败时返回 None。

    Notes:
        访问 ipinfo.io 提供的全球公共接口:
            https://ipinfo.io/json

        返回的数据为 JSON 格式，包含以下典型字段:
            - ip: 出口公网 IP 地址。
            - hostname: 对应主机名（若可解析）。
            - city: 城市名称。
            - region: 省份或地区名称。
            - country: 国家代码（如 CN、US、JP）。
            - loc: 经纬度（格式: "纬度,经度"）。
            - org: 所属组织或 ISP（网络运营商名称）。
            - postal: 邮政编码（若有）。
            - timezone: 时区（如 "Asia/Shanghai"）。

        该接口由 ipinfo.io 官方提供，无需认证，全球可访问。
        若请求失败或响应异常，函数返回 None。
    """
    url = "https://ipinfo.io/json"
    try:
        响应对象 = requests.get(url, timeout=5)
        if 响应对象.status_code == 200:
            return 响应对象.json()
        return None
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    # 所有响应均在本机生成。
    响应 = Mock(status_code=200, text="")
    响应.json.return_value = {"city": "示例城市", "ip": "192.0.2.7"}

    # 示例1：读取模拟服务记录
    with patch("requests.get", return_value=响应):
        print(取IP信息_ipinfo())

    # 示例2：查看请求使用的超时与网址
    with patch("requests.get", return_value=响应) as 请求:
        取IP信息_ipinfo()
        print(请求.call_args)

    # 示例3：服务返回限流状态
    with patch("requests.get", return_value=Mock(status_code=429)):
        print(取IP信息_ipinfo())

    # 示例4：网络读取超时
    with patch("requests.get", side_effect=TimeoutError("读取超时")):
        print(取IP信息_ipinfo())

    # 示例5：服务返回空对象
    空响应 = Mock(status_code=200)
    空响应.json.return_value = {}
    with patch("requests.get", return_value=空响应):
        print(取IP信息_ipinfo())

    # 示例6：根据返回数据制作状态摘要
    with patch("requests.get", return_value=响应):
        结果 = 取IP信息_ipinfo()
        print(结果.get("city") if isinstance(结果, dict) else "服务未返回数据")
