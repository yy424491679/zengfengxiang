from __future__ import annotations

import requests

if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.http"

from .._HTTP传输 import 执行请求


def POST(网址: str, **选项) -> requests.Response:
    """向网址提交表单或 JSON，返回可查看状态和内容的响应。

    功能说明:
        向网址提交表单或 JSON，返回可查看状态和内容的响应。

    Args:
        网址 (str): 要请求的资源地址，包含 http:// 或 https://。
        **选项 (Any): 传给请求入口的关键字选项，例如 params、headers、会话或超时设置。

    Returns:
        requests.Response: 含状态码、响应头和响应体的响应对象。默认只接收 2xx。状态异常抛出 requests.HTTPError，断线或超时抛出对应的网络异常。
        默认发送一次且不跟随重定向。确定业务允许重复提交后，可以显式开启重发。

    Notes:
        网址带 http:// 或 https://。用 data 字典传表单，或用 json 传可序列化的数据。用 headers 传请求头。
        其余选项见 发送请求，如连接超时、读取超时、最多尝试次数、会话。
    """
    return 执行请求("POST", 网址, **选项)


if __name__ == "__main__":
    from unittest.mock import patch

    地址 = "https://example.invalid/books"
    模拟响应 = requests.Response()
    模拟响应.status_code = 200
    模拟响应._content = b'{"stock": 5}'
    模拟响应._content_consumed = True

    with patch.object(requests, "request", return_value=模拟响应) as 请求:
        # 示例1：查看是否收到成功响应
        print(POST(地址).status_code)
        # 示例2：提交表单
        print(POST(地址, data={"title": "日报"}).text)
        # 示例3：提交 JSON 对象
        print(POST(地址, json={"title": "日报", "count": 2}).json())
        # 示例4：拒绝空网址
        try:
            POST("")
        except ValueError as 错误:
            print(错误)
        # 示例5：报告网络中断
        请求.side_effect = requests.ConnectionError("模拟断线")
        try:
            POST(地址, 最多尝试次数=1)
        except requests.ConnectionError as 错误:
            print(错误)
        # 示例6：提交一批补货申请后，读取返回的库存数
        请求.side_effect = None
        补货 = [{"书号": "A", "数量": 2}, {"书号": "B", "数量": 3}]
        响应 = POST(地址, json={"items": 补货})
        print("库存数量", 响应.json()["stock"])

