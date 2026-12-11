import re

import requests


def 获取外网IP():
    """获取当前网络出口对应的外网 IP 信息。

    功能说明:
        - 这个函数用于向外部服务查询当前设备对外显示的公网 IP。
        - 它适合做网络环境排查、代理检测、服务器登记和远程调试。
        - 如果查询失败，函数会返回 ``None``，这样你可以先判断再继续处理。

    返回值
        成功时返回外网 IP 字符串；失败时返回 ``None``。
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
    print("===== 示例1：基础用法-直接获取外网IP =====")
    print("结果:", 获取外网IP())

    print("\n===== 示例2：基础用法-配合说明文字输出 =====")
    外网IP = 获取外网IP()
    print("结果:", f"当前外网IP：{外网IP}")

    print("\n===== 示例3：边界情况-判断是否成功获取 =====")
    外网IP = 获取外网IP()
    print("结果:", 外网IP is not None)

    print("\n===== 示例4：边界情况-查看返回值类型 =====")
    外网IP = 获取外网IP()
    print("结果:", type(外网IP).__name__ if 外网IP is not None else None)

    print("\n===== 示例5：异常情况-网络失败时会返回None =====")
    print("结果:", 获取外网IP())

    print("\n===== 示例6：应用场景-把当前公网地址写入服务器登记信息 =====")
    服务器登记 = {
        "节点名称": "采集节点01",
        "外网IP": 获取外网IP(),
    }
    print("结果:", 服务器登记)
