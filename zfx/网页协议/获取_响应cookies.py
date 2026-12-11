def 获取_响应cookies(响应对象):
    """从服务器响应对象中获取 cookies。

    功能说明:
        如果响应对象为 None 或出错，则返回空字典。

    Args:
        响应对象 (requests.Response): requests.get / post 返回的 Response 对象。
            如果传入 None，则直接返回空字典。

    Returns:
        dict[str, str]: 以 Cookie 名为键、值为字符串的字典；无 Cookie、无响应或读取失败时返回空字典。

    Notes:
        异常处理逻辑：
            - 如果 响应对象 为 None，立即返回 {}。
            - 如果访问 .cookies 出错，也会返回 {}。


            - requests.Response.cookies 本身是一个 CookieJar 对象。
            - 通过 dict(响应对象.cookies) 可以将其转换为标准字典。
            - 如果需要在后续请求中使用 cookies，可以直接传给 requests 的 cookies 参数。

    Examples:
        >>> import requests
        >>> r = requests.get("https://httpbin.org/cookies/set?name=value")
        >>> cookies = 获取_响应cookies(r)
        >>> print(cookies)
        {'name': 'value'}

        >>> cookies = 获取_响应cookies(None)
        >>> print(cookies)
        {}
    """
    try:
        if 响应对象 is None:
            return {}
        # 转换为普通 dict，避免返回 CookieJar
        return dict(响应对象.cookies)
    except Exception:
        return {}


if __name__ == "__main__":
    from types import SimpleNamespace

    # 示例1：读取响应属性
    print(获取_响应cookies(SimpleNamespace(cookies={"theme": "light"})))

    # 示例2：读取另一种返回内容
    print(获取_响应cookies(SimpleNamespace(cookies={"lang": "zh", "theme": "dark"})))

    # 示例3：处理空值
    print(获取_响应cookies(SimpleNamespace(cookies={})))

    # 示例4：请求没有返回响应
    print(获取_响应cookies(None))

    # 示例5：响应缺少对应属性
    print(获取_响应cookies(object()))

    # 示例6：在业务处理中使用返回值
    状态 = 获取_响应cookies(SimpleNamespace(cookies={"lang": "zh", "theme": "dark"}))
    print(状态.get("lang", "默认语言"))
