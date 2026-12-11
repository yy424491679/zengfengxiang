def 获取_HTTP状态码(响应对象):
    """从服务器响应对象中获取 HTTP 状态码。

    功能说明:
        如果响应对象为 None 或出错，则返回 None。

    Args:
        响应对象 (requests.Response): requests.get / post 返回的 Response 对象。
            如果传入 None，则直接返回 None。

    Returns:
        int | None: 服务器响应的 HTTP 状态码，无有效响应或读取失败时为 None。

    Notes:
        异常处理逻辑：
            - 如果 响应对象 为 None，立即返回 None。
            - 如果访问 .status_code 出错，返回 None。


            - 仅返回状态码，不会判断是否请求成功。
            - 如果需要判断成功与否，可以结合 `r.ok` 或 `r.raise_for_status()`。

    Examples:
        >>> import requests
        >>> r = requests.get("https://httpbin.org/status/404")
        >>> 状态码 = 获取_HTTP状态码(r)
        >>> print(状态码)
        404

        >>> 状态码 = 获取_HTTP状态码(None)
        >>> print(状态码)
        None
    """
    try:
        if 响应对象 is None:
            return None
        return 响应对象.status_code
    except Exception:
        return None


if __name__ == "__main__":
    from types import SimpleNamespace

    # 示例1：读取响应属性
    print(获取_HTTP状态码(SimpleNamespace(status_code=200)))

    # 示例2：读取另一种返回内容
    print(获取_HTTP状态码(SimpleNamespace(status_code=404)))

    # 示例3：处理空值
    print(获取_HTTP状态码(SimpleNamespace(status_code=None)))

    # 示例4：请求没有返回响应
    print(获取_HTTP状态码(None))

    # 示例5：响应缺少对应属性
    print(获取_HTTP状态码(object()))

    # 示例6：在业务处理中使用返回值
    状态 = 获取_HTTP状态码(SimpleNamespace(status_code=404))
    print("成功" if 状态 == 200 else "稍后复查")
