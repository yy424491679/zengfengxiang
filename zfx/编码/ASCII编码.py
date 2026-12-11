def ASCII编码(字符串):
    """
    将每个字符转换为 Unicode 码位，ASCII 字符对应 0 到 127。

    参数:
        - 字符串 (str): 要进行编码的字符串。

    返回:
        - 每个字符对应的 Unicode 码位列表 (list)。失败则返回 None
    """
    try:
        编码后的列表 = [ord(char) for char in 字符串]
        return 编码后的列表
    except Exception:
        return None