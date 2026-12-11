import re

import requests


def 获取外网IP():
    """获取当前网络出口对应的外网 IP 信息。

    功能说明:
        - 这个函数用于向外部服务查询当前设备对外显示的公网 IP。
        - 它适合做网络环境排查、代理检测、服务器登记和远程调试。
        - 如果查询失败，函数会返回 ``None``，这样你可以先判断再继续处理。

    Returns:
        str | None: 成功时返回外网 IP 字符串；失败时返回 ``None``。
    """
    try:
        响应 = requests.get("http://myip.ipip.net/", timeout=5)
        if 响应.status_code != 200:
            return None

        文本 = 响应.text.strip()
        匹配结果 = re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", 文本)
        if 匹配结果:
            return 匹配结果.group(0)
        return 文本 or None
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    with patch.object(requests, "get") as 请求:
        print("示例1：服务返回地址")
        请求.return_value = Mock(status_code=200, text="IP: 192.0.2.1")
        print(获取外网IP())

        print("示例2：没有地址时返回文本")
        请求.return_value.text = "unknown"
        print(获取外网IP())

        print("示例3：空响应")
        请求.return_value.text = ""
        print(获取外网IP())

        print("示例4：服务器响应失败")
        请求.return_value.status_code = 503
        print(获取外网IP())

        print("示例5：请求超时")
        请求.side_effect = requests.Timeout("模拟超时")
        print(获取外网IP())

        print("示例6：应用场景：准备网络诊断记录")
        请求.side_effect = None
        请求.return_value = Mock(status_code=200, text="出口 192.0.2.8")
        print({"出口": 获取外网IP() or "未知"})
