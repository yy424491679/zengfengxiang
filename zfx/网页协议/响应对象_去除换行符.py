def 响应对象_去除换行符(响应对象):
    """从服务器响应对象中获取文本内容，并移除其中的所有换行符。

    功能说明:
        从服务器响应对象中获取文本内容，并移除其中的所有换行符
        （包括 '\\n' 和 '\\r'），返回一行连续的字符串。

    Args:
        响应对象 (requests.Response): requests.Response 类型对象，通常是 requests.get/post 的返回值。
            若传入 None，则直接返回空字符串。

    Returns:
        str: 移除回车和换行符后的文本；输入无效或处理失败时返回空字符串。

    Notes:
        异常处理逻辑：
            - 如果 响应对象 为 None，立即返回空字符串。
            - 如果读取 .text 或替换时出错，也会返回空字符串。


            - 本函数仅去除换行符，不会去除空格或制表符。
            - 如果需要更复杂的清理（如去掉多余空格、HTML 标签），应在此基础上再做处理。

    Examples:
        >>> import requests
        >>> r = requests.get("https://httpbin.org/get")
        >>> 内容 = 响应对象_去除换行符(r)
        >>> print(内容[:80])
        '{"args": {}, "headers": {"Accept": "*/*", "Host": "httpbin.org", ...'
    """
    try:
        if 响应对象 is None:
            return ''
        文本内容 = 响应对象.text
        return 文本内容.replace('\n', '').replace('\r', '')
    except Exception:
        return ''


if __name__ == "__main__":
    from types import SimpleNamespace

    # 示例1：处理有内容的输入
    print(响应对象_去除换行符(SimpleNamespace(text="甲\n乙")))

    # 示例2：检查分隔符或换行边界
    print(响应对象_去除换行符(SimpleNamespace(text="甲\r\n乙")))

    # 示例3：空文本
    print(响应对象_去除换行符(SimpleNamespace(text="")))

    # 示例4：没有收到响应
    print(响应对象_去除换行符(None))

    # 示例5：格式不符合预期
    print(响应对象_去除换行符(object()))

    # 示例6：从业务数据中提取字段
    值 = 响应对象_去除换行符(SimpleNamespace(text="交易号:\nA001\r\n"))
    print(值.removeprefix("交易号:"))
