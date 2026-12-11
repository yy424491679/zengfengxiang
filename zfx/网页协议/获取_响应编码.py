def 获取_响应编码(响应对象):
    """
    功能说明:
        从服务器响应对象中获取编码格式（encoding）。
        如果响应对象为 None 或出错，则返回空字符串。

    参数：
        - 响应对象 (requests.Response)：
            requests.get / post 返回的 Response 对象。
            如果传入 None，则直接返回 ""。

    返回：
        - str：
            响应的编码格式，例如 "utf-8"、"ISO-8859-1"。
        - ""：
            当 响应对象 为 None 或出现异常时，返回空字符串。

    异常处理逻辑：
        - 如果 响应对象 为 None，立即返回 ""。
        - 如果访问 .encoding 出错，也会返回 ""。

    示例：
        >>> import requests
        >>> r = requests.get("https://httpbin.org/html")
        >>> 编码 = 获取_响应编码(r)
        >>> print(编码)
        "utf-8"

        >>> 编码 = 获取_响应编码(None)
        >>> print(编码)
        ""

    注意事项：
        - requests 会自动根据 HTTP 头或页面内容推测编码。
        - 如果需要更准确的编码，可以结合 `r.apparent_encoding`。
        - 修改 `r.encoding` 会影响 `r.text` 的解码方式。
    """
    try:
        if 响应对象 is None:
            return ''
        return 响应对象.encoding or ''
    except Exception:
        return ''


if __name__ == "__main__":
    from types import SimpleNamespace

    # 示例1：读取响应属性
    print(获取_响应编码(SimpleNamespace(encoding="utf-8")))

    # 示例2：读取另一种返回内容
    print(获取_响应编码(SimpleNamespace(encoding="gbk")))

    # 示例3：处理空值
    print(获取_响应编码(SimpleNamespace(encoding=None)))

    # 示例4：请求没有返回响应
    print(获取_响应编码(None))

    # 示例5：响应缺少对应属性
    print(获取_响应编码(object()))

    # 示例6：在业务处理中使用返回值
    状态 = 获取_响应编码(SimpleNamespace(encoding="gbk"))
    print("通知".encode("gbk").decode(状态 or "utf-8"))
