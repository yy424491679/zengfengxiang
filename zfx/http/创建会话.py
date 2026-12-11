from collections.abc import Mapping
from http.cookiejar import CookieJar

import requests


def 创建会话(请求头: Mapping | None = None, *, cookies: CookieJar | None = None) -> requests.Session:
    """创建一个可重复使用的 HTTP 会话，在连续访问同一服务时共享连接、默认请求头和 cookie。

    功能说明:
        创建一个可重复使用的 HTTP 会话，在连续访问同一服务时共享连接、默认请求头和 cookie。

    Args:
        请求头 (Mapping | None): 此会话后续请求默认携带的 HTTP 请求头。
        cookies (CookieJar | None): 给新会话准备的 Cookie 容器，可省略。

    Returns:
        requests.Session: 返回 requests.Session。使用 with 创建会话() as 会话，结束时自动释放连接。
        将会话传给 GET、POST 或 发送请求 的 会话 参数。每个线程单独创建自己的会话；
        会话维护的 cookie 和默认请求头会随请求变化。

    Notes:
        请求头为可选字典，如 {"Accept": "application/json"}。cookies 可传带域名的
        RequestsCookieJar，手动添加时用 jar.set(名称, 值, domain="example.org", path="/")。
        该域 cookie 可用于 example.org 及它的子域。互不相关的网站各自创建会话。
    """
    if 请求头 is not None and not isinstance(请求头, Mapping):
        raise TypeError("请求头应为映射，例如字典")
    if 请求头 and any(str(键).lower() == "cookie" for 键 in 请求头):
        raise ValueError("会话默认头不能设置 Cookie，请使用带明确域名的 CookieJar")
    if cookies is not None:
        if not isinstance(cookies, CookieJar):
            raise TypeError("会话 cookies 需要带明确域名的 CookieJar")
        if any(not 项.domain for 项 in cookies):
            raise ValueError("会话中的每个 cookie 都需要明确的域名")
    会话 = requests.Session()
    try:
        if 请求头:
            会话.headers.update(请求头)
        if cookies:
            会话.cookies.update(cookies)
        return 会话
    except Exception:
        会话.close()
        raise


if __name__ == "__main__":
    # 示例1：检查默认请求头
    with 创建会话() as 客户端:
        print(客户端.headers["User-Agent"])
    # 示例2：设置返回类型偏好
    with 创建会话({"Accept": "application/json"}) as 客户端:
        print(客户端.headers["Accept"])
    # 示例3：将初始 cookie 的发送范围限制到指定域
    饼干 = requests.cookies.RequestsCookieJar()
    饼干.set("lang", "zh", domain="example.invalid", path="/")
    with 创建会话(cookies=饼干) as 客户端:
        print(客户端.cookies.get_dict())
    # 示例4：没有自定义设置
    with 创建会话({}) as 客户端:
        print(len(客户端.cookies))
    # 示例5：识别错误类型
    try:
        创建会话("Accept")
    except TypeError as 错误:
        print(错误)
    # 示例6：在一个客户端统一维护多页请求的语言和头信息
    with 创建会话({"Accept": "application/json"}, cookies=饼干) as 客户端:
        for 页 in (1, 2):
            请求 = requests.Request("GET", "https://example.invalid/catalog", params={"page": 页})
            就绪 = 客户端.prepare_request(请求)
            print(就绪.url, 就绪.headers["Accept"], 就绪.headers.get("Cookie"))

