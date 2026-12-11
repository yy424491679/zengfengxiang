from __future__ import annotations

from typing import Dict, Optional, Union

import requests


def DELETE(
    url: str,
    headers: Optional[Dict[str, str]] = None,
    cookies: Optional[Dict[str, str]] = None,
    timeout: Union[int, float] = 10,
    allow_redirects: bool = True,
    verify: bool = True,
    proxies: Optional[Dict[str, str]] = None,
) -> Optional[requests.Response]:
    """
    功能说明:
        发送 HTTP DELETE 请求并返回响应对象（requests.Response）。

    本函数用于删除服务器端资源，设计目标与 GET / POST 保持一致：
        - 成功返回 requests.Response
        - 任意异常（网络错误/超时/参数错误等）返回 None
        - 函数内部不抛出异常

    使用说明:
        - DELETE 请求通常不包含请求体（payload）
        - 若后端需要鉴权或额外信息，可通过 headers / cookies 传递

    参数：
        url (str): 目标 URL，例如 "https://example.com/api/resource/123".
        headers (Optional[Dict[str, str]]): 请求头字典。
        cookies (Optional[Dict[str, str]]): Cookie 字典。
        timeout (Union[int, float]): 超时时间（秒）。
        allow_redirects (bool): 是否允许自动跟随重定向。
        verify (bool): 是否验证 HTTPS 证书。
        proxies (Optional[Dict[str, str]]): 代理配置。

    返回值：
        Optional[requests.Response]:
            - 成功：返回 响应对象（requests.Response）
            - 失败：返回 None
    """
    if not isinstance(url, str) or not url.strip():
        return None

    try:
        响应 = requests.delete(
            url=url,
            headers=headers,
            cookies=cookies,
            timeout=timeout,
            allow_redirects=allow_redirects,
            verify=verify,
            proxies=proxies,
        )
        return 响应
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    网址 = "https://example.org/books"
    响应 = Mock(status_code=200, text="书单")
    响应.json.return_value = {"books": ["春日", "夏夜"]}

    # 示例1：发起一次模拟请求
    with patch("requests.delete", return_value=响应):
        结果 = DELETE(网址)
        print(getattr(结果, "status_code", 结果))

    # 示例2：传入查询、正文或请求头
    with patch("requests.delete", return_value=响应) as 请求:
        DELETE(网址, headers={"If-Match": "v1"})
        print(请求.call_args)

    # 示例3：空网址的返回值
    print(DELETE(""))

    # 示例4：连接中断
    with patch("requests.delete", side_effect=TimeoutError("读取超时")):
        print(DELETE(网址))

    # 示例5：检查服务端的失败响应
    错误响应 = Mock(status_code=503, text="维护中")
    错误响应.raise_for_status.side_effect = RuntimeError("服务暂停")
    with patch("requests.delete", return_value=错误响应):
        结果 = DELETE(网址)
        print(getattr(结果, "status_code", 结果))

    # 示例6：将响应整理成书单或执行结果
    with patch("requests.delete", return_value=响应):
        结果 = DELETE(网址, headers={"If-Match": "v1"})
        print("移除成功" if getattr(结果, "status_code", 0) in (200, 204) else "保留记录")
