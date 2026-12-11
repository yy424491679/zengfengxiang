def 响应对象_取行数(响应对象):
    """从服务器响应对象的文本中，统计总行数。

    功能说明:
        行数按换行符进行分割，自动兼容 \\n / \\r\\n / \\r。

    Args:
        响应对象 (requests.Response): requests.Response 类型对象，通常是 requests.get/post 的返回值。
            若传入 None，则直接返回 0。

    Returns:
        int: 文本按行拆分得到的行数；空内容、输入无效或读取失败时返回 0。

    Notes:
        异常处理逻辑：
            - 如果 响应对象 为 None，立即返回 0。
            - 如果读取 .text 或分割时出错，返回 0。


            - 使用 .splitlines() 分割，能兼容不同平台的换行符。
            - 返回的是文本的逻辑行数，不包含换行符本身。

    Examples:
        >>> import requests
        >>> r = requests.get("https://httpbin.org/stream/3")
        >>> 行数 = 响应对象_取行数(r)
        >>> print(行数)
        3

        >>> 无效 = 响应对象_取行数(None)
        >>> print(无效)
        0
    """
    try:
        if 响应对象 is None:
            return 0
        文本内容 = 响应对象.text
        return len(文本内容.splitlines())
    except Exception:
        return 0


if __name__ == "__main__":
    from types import SimpleNamespace

    # 示例1：处理有内容的输入
    print(响应对象_取行数(SimpleNamespace(text="第一行\n第二行")))

    # 示例2：检查分隔符或换行边界
    print(响应对象_取行数(SimpleNamespace(text="第一行\n")))

    # 示例3：空文本
    print(响应对象_取行数(SimpleNamespace(text="")))

    # 示例4：没有收到响应
    print(响应对象_取行数(None))

    # 示例5：格式不符合预期
    print(响应对象_取行数(object()))

    # 示例6：从业务数据中提取字段
    值 = 响应对象_取行数(SimpleNamespace(text="时间,温度\n09:00,18\n10:00,20"))
    print("记录条数", max(0, 值 - 1))
