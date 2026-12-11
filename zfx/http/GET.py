from __future__ import annotations

import requests

if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.http"

from .._HTTP传输 import 执行请求


def GET(网址: str, **选项) -> requests.Response:
    """从网址取得数据，返回可读取 .text、.content 或 .json() 的响应。

    功能说明:
        从网址取得数据，返回可读取 .text、.content 或 .json() 的响应。

    Args:
        网址 (str): 要请求的资源地址，包含 http:// 或 https://。
        **选项 (Any): 传给请求入口的关键字选项，例如 params、headers、会话或超时设置。

    Returns:
        requests.Response: 含状态码、响应头和响应体的响应对象。默认只接收 2xx。状态异常抛出 requests.HTTPError，断线或超时抛出对应的网络异常。
        暂时性错误默认最多尝试三次，含第一次。可传 最多尝试次数=1 关闭重试。

    Notes:
        网址带 http:// 或 https://。用 params 字典传查询参数。用 headers 传请求头。
        其余选项见 发送请求，如连接超时、读取超时、最多尝试次数、会话。
    """
    return 执行请求("GET", 网址, **选项)


if __name__ == "__main__":
    from unittest.mock import patch

    地址 = "https://example.invalid/books"
    模拟响应 = requests.Response()
    模拟响应.status_code = 200
    模拟响应._content = b'{"stock": 5}'
    模拟响应._content_consumed = True

    with patch.object(requests, "request", return_value=模拟响应) as 请求:
        # 示例1：查看是否收到成功响应
        print(GET(地址).status_code)
        # 示例2：请求第二页
        print(GET(地址, params={"page": 2}).text)
        # 示例3：设置连接与读取超时
        print(GET(地址, 连接超时=2, 读取超时=8).json())
        # 示例4：拒绝空网址
        try:
            GET("")
        except ValueError as 错误:
            print(错误)
        # 示例5：报告网络中断
        请求.side_effect = requests.ConnectionError("模拟断线")
        try:
            GET(地址, 最多尝试次数=1)
        except requests.ConnectionError as 错误:
            print(错误)
        # 示例6：带请求头取得库存，汇总两批书
        请求.side_effect = None
        合计 = sum(GET(地址, params={"batch": 批次}, headers={"Accept": "application/json"}).json()["stock"]
                 for 批次 in ("早班", "晚班"))
        print("库存合计", 合计)

