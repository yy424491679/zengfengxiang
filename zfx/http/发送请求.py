from __future__ import annotations

import requests

if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.http"

from .._HTTP传输 import 执行请求


def 发送请求(
    方法: str, 网址: str, *, 会话: requests.Session | None = None,
    连接超时: float = 5, 读取超时: float = 15, 最多尝试次数: int | None = None,
    允许重发: bool = False, 重试间隔: float = 0.5, 跟随重定向: bool | None = None,
    检查状态: bool = True, **请求参数,
) -> requests.Response:
    """向网址发送一次指定方法的 HTTP 请求，返回可读取状态码、响应头和内容的 Response。

    功能说明:
        向网址发送一次指定方法的 HTTP 请求，返回可读取状态码、响应头和内容的 Response。

    Args:
        方法 (str): HTTP 方法，例如 GET 或 POST。
        网址 (str): 要请求的资源地址，包含 http:// 或 https://。
        会话 (requests.Session | None): 可复用连接和 Cookie 的 requests.Session；省略时按本次请求处理。
        连接超时 (float): 建立网络连接最多等待的秒数。
        读取超时 (float): 连接建立后等待下一批响应数据的超时秒数。
        最多尝试次数 (int | None): 含第一次在内的尝试上限；None 使用本函数默认策略。
        允许重发 (bool): 是否允许重试可能更改服务器状态的请求，启用前需确认操作可以安全重复。
        重试间隔 (float): 两次请求尝试之间的等待基准秒数。
        跟随重定向 (bool | None): 是否跟随服务器重定向；None 采用该方法的默认行为。
        检查状态 (bool): 是否要求最终状态为 2xx；启用时，其余状态（包括未跟随的重定向）会触发 HTTPError。
        **请求参数 (Any): 传给 requests 的关键字选项，例如 params、headers、json 或 data。

    Returns:
        requests.Response: 返回 requests.Response；使用 stream=True 时请用 with 及时关闭。检查状态=False 时返回
        首个 HTTP 响应，包括 3xx、4xx 或 5xx。检查开启时仅对 408、429、500、502、503、504
        重试。连接错误、超时和分块传输中断可重试；TLS 证书错误直接抛出。重试用尽抛出原始
        RequestException 子类，HTTPError 的 response 可查看状态码和响应头。流式响应交给调用者
        后发生的读取错误不会重新发送。最多尝试次数控制本函数的调用次数；一次调用内可能跟随重定向。
        自定义会话若另外设置了传输适配器重试、认证或重发钩子，还需考虑它们自己的发送次数。

    Notes:
        方法例如 GET、POST、PUT、PATCH、DELETE、HEAD。网址带 http:// 或 https://。
        会话可传 创建会话() 返回的 Session，复用连接和 cookie；由创建者负责关闭。
        连接超时和读取超时分别限制建立连接和一次等待读取的秒数，不是整次下载的总时限。
        最多尝试次数包含第一次发送。GET、HEAD、OPTIONS 默认最多 3 次，其他方法默认 1 次。
        对可能改变服务器数据的方法，只有明确指定 允许重发=True 才能设置多次尝试或开启重定向。
        重试间隔为首次等待秒数，此后翻倍，每次最多 30 秒。服务器要求等待超过 30 秒时直接报告错误。
        跟随重定向默认只对 GET、HEAD、OPTIONS 开启。检查状态默认要求 2xx。
        请求参数使用 Requests 名称，例如 params（查询参数）、headers（请求头）、json（JSON 数据）、
        data（表单或字节）、files（上传文件）、cookies、auth、verify、proxies、stream。
        上传文件或一次性迭代器请用一次尝试并关闭重定向，以免重复读取数据。
        cookies 字典仅用于当前地址，请显式关闭重定向；需跟随重定向时使用带域名的 CookieJar。
    """
    return 执行请求(
        方法, 网址, 会话=会话, 连接超时=连接超时, 读取超时=读取超时, 最多尝试次数=最多尝试次数,
        允许重发=允许重发, 重试间隔=重试间隔, 跟随重定向=跟随重定向, 检查状态=检查状态, **请求参数,
    )


if __name__ == "__main__":
    from unittest.mock import patch

    地址 = "https://example.invalid/books"
    正常 = requests.Response()
    正常.status_code, 正常._content = 200, b'{"total": 2}'
    不存在 = requests.Response()
    不存在.status_code, 不存在._content, 不存在._content_consumed = 404, b"", True

    with patch.object(requests, "request", return_value=正常) as 模拟:
        # 示例1：查看响应状态
        print(发送请求("GET", 地址).status_code)
        # 示例2：传查询参数
        print(发送请求("GET", 地址, params={"page": 2}).json())
        # 示例3：提交 JSON，默认发送一次
        print(发送请求("POST", 地址, json={"title": "书目"}).status_code)
        # 示例4：捕获错误参数
        try:
            发送请求("GET", 地址, 读取超时=0)
        except ValueError as 错误:
            print(错误)
        # 示例5：自行判断状态码
        模拟.return_value = 不存在
        print(发送请求("GET", 地址, 检查状态=False).status_code)
        # 示例6：临时断线后第二次取得库存总数
        模拟.side_effect = [requests.ConnectionError("断线"), 正常]
        响应 = 发送请求("GET", 地址, 最多尝试次数=2, 重试间隔=0)
        print("库存合计", 响应.json()["total"])

