from __future__ import annotations

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    # 按文件路径运行时，避免分类目录 http、json 遮住标准库的同名包。
    if sys.path and Path(sys.path[0]).resolve() == Path(__file__).resolve().parent:
        sys.path[0] = str(Path(__file__).resolve().parents[1])

from collections.abc import Mapping
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from http.cookiejar import CookieJar
import math
import re
import time

import requests


def 执行请求(
    方法: str, 网址: str, *, 会话: requests.Session | None = None,
    连接超时: float = 5, 读取超时: float = 15, 最多尝试次数: int | None = None,
    允许重发: bool = False, 重试间隔: float = 0.5, 跟随重定向: bool | None = None,
    检查状态: bool = True, **请求参数,
) -> requests.Response:
    """供各公开入口共用的 HTTP 传输逻辑，执行连接、重试、状态检查，返回原始响应。

    功能说明:
        供各公开入口共用的 HTTP 传输逻辑，执行连接、重试、状态检查，返回原始响应。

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
        requests.Response: 请求完成后的响应。网络错误或启用状态检查时的 HTTP 错误会抛出。
    """
    if not isinstance(方法, str) or not re.fullmatch(r"[!#$%&'*+.^_`|~0-9A-Za-z-]+", 方法):
        raise ValueError("方法必须是有效的 HTTP 方法名")
    方法 = 方法.upper()
    if not isinstance(网址, str) or not 网址.strip():
        raise ValueError("网址不能为空")
    安全方法 = 方法 in {"GET", "HEAD", "OPTIONS"}
    if 最多尝试次数 is None:
        最多尝试次数 = 3 if 安全方法 else 1
    if type(最多尝试次数) is not int or 最多尝试次数 < 1:
        raise ValueError("最多尝试次数必须是正整数")
    if 跟随重定向 is None:
        跟随重定向 = 安全方法
    if any(type(值) is not bool for 值 in (允许重发, 跟随重定向, 检查状态)):
        raise TypeError("允许重发、跟随重定向和检查状态必须传 True 或 False")
    if not 安全方法 and not 允许重发 and (最多尝试次数 > 1 or 跟随重定向):
        raise ValueError("这种方法可能改变服务器数据，重试或跟随重定向前须显式设置 允许重发=True")
    for 名称, 值 in (("连接超时", 连接超时), ("读取超时", 读取超时), ("重试间隔", 重试间隔)):
        if isinstance(值, bool) or not isinstance(值, (float, int)) or not math.isfinite(值):
            raise ValueError(f"{名称}须为有限的秒数")
        if 值 < 0 or (名称 != "重试间隔" and 值 == 0):
            raise ValueError(f"{名称}数值无效")
    if {"timeout", "allow_redirects", "method", "url"} & 请求参数.keys():
        raise TypeError("请通过 方法、网址、连接超时、读取超时、跟随重定向 设置对应选项")
    if 会话 is not None:
        if any(not 项.domain for 项 in 会话.cookies):
            raise ValueError("会话含无域 cookie，请限定域名")
        if "Cookie" in 会话.headers:
            raise ValueError("请使用会话的带域 cookie，避免在默认头中发送 Cookie")
    饼干 = 请求参数.get("cookies")
    if isinstance(饼干, CookieJar):
        if any(not 项.domain for 项 in 饼干):
            raise ValueError("CookieJar 中每个 cookie 都需要明确的域名")
    elif 饼干 and 跟随重定向:
        raise ValueError("使用 cookies 字典时请设置 跟随重定向=False，或改用带域名的 CookieJar")

    def 可重复编码(值):
        if isinstance(值, Mapping):
            return all(可重复编码(项) for 项 in 值.values())
        if isinstance(值, (tuple, list)):
            return all(可重复编码(项) for 项 in 值)
        return 值 is None or isinstance(值, (str, bytes, bytearray, int, float))

    if 最多尝试次数 > 1 or 跟随重定向:
        if 请求参数.get("files") or any(not 可重复编码(请求参数.get(键)) for 键 in ("data", "params")):
            raise ValueError("上传或流式数据请设置 最多尝试次数=1、跟随重定向=False")

    def 服务器等待秒数(响应):
        值 = 响应.headers.get("Retry-After", "").strip()
        if 值.isascii() and 值.isdigit():
            有效数字 = 值.lstrip("0")
            return int(有效数字 or "0") if len(有效数字) <= 3 else math.inf
        if 值:
            try:
                时间 = parsedate_to_datetime(值)
                if 时间.tzinfo is None:
                    时间 = 时间.replace(tzinfo=timezone.utc)
                return max(0, (时间 - datetime.now(timezone.utc)).total_seconds())
            except (ValueError, TypeError, OverflowError):
                pass
        return 0

    请求 = requests.request if 会话 is None else 会话.request
    间隔 = min(float(重试间隔), 30.0)
    for 次数 in range(1, 最多尝试次数 + 1):
        等待 = 间隔
        try:
            响应 = 请求(方法, 网址, timeout=(连接超时, 读取超时), allow_redirects=跟随重定向, **请求参数)
        except requests.exceptions.SSLError:
            raise
        except (requests.ConnectionError, requests.Timeout, requests.exceptions.ChunkedEncodingError):
            if 次数 == 最多尝试次数:
                raise
        else:
            if not 检查状态 or 200 <= 响应.status_code < 300:
                return 响应
            可重试 = 响应.status_code in {408, 429, 500, 502, 503, 504}
            if 可重试:
                等待 = max(间隔, 服务器等待秒数(响应))
            响应.close()
            if not 可重试 or 次数 == 最多尝试次数 or 等待 > 30:
                raise requests.HTTPError(f"{方法} 返回 HTTP {响应.status_code}", response=响应, request=响应.request)
        if 等待:
            time.sleep(等待)
        间隔 = min(间隔 * 2, 30.0)


if __name__ == "__main__":
    from unittest.mock import patch

    地址 = "https://example.invalid/books"
    正常 = requests.Response()
    正常.status_code, 正常._content = 200, b'{"total": 2}'
    不存在 = requests.Response()
    不存在.status_code, 不存在._content, 不存在._content_consumed = 404, b"", True

    with patch.object(requests, "request", return_value=正常) as 模拟:
        # 示例1：查看响应状态
        print(执行请求("GET", 地址).status_code)
        # 示例2：传查询参数
        print(执行请求("GET", 地址, params={"page": 2}).json())
        # 示例3：提交 JSON，默认发送一次
        print(执行请求("POST", 地址, json={"title": "书目"}).status_code)
        # 示例4：捕获错误参数
        try:
            执行请求("GET", 地址, 读取超时=0)
        except ValueError as 错误:
            print(错误)
        # 示例5：自行判断状态码
        模拟.return_value = 不存在
        print(执行请求("GET", 地址, 检查状态=False).status_code)
        # 示例6：临时断线后第二次取得库存总数
        模拟.side_effect = [requests.ConnectionError("断线"), 正常]
        响应 = 执行请求("GET", 地址, 最多尝试次数=2, 重试间隔=0)
        print("库存合计", 响应.json()["total"])

