def ASCII解码(编码列表):
    """
    将 Unicode 码位序列还原为字符，也可解码 ASCII 范围以外的码位。

    参数:
        - 编码列表 (list): 由整数组成的字符码位列表。

    返回:
        - 解码后的字符串 (str)。失败则返回 None
    """
    try:
        解码后的字符串 = ''.join(chr(num) for num in 编码列表)
        return 解码后的字符串
    except Exception:
        return None