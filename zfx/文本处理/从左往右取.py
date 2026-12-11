def 从左往右取(字符串, 字符数量):
    """从文本左侧开始取出指定数量的字符。

    功能说明:
        - 这个函数用于从一段文本的左边开始截取内容。
        - 常用于取编号前缀、文件名前缀、账号开头几位等场景。
        - 如果字符数量大于文本长度，会返回整个文本。
        - 参数非法或发生异常时返回 False。

    Args:
        字符串 (str): 要处理的原始文本。
        字符数量 (int): 要从左侧取出的字符数量。

    Returns:
        str | Literal[False]: 成功时返回截取后的字符串；失败时返回 False。

    Notes:
        - 字符数量不能为负数；
        - 字符数量为 0 时返回空字符串。
    """
    try:
        if not isinstance(字符串, str) or not isinstance(字符数量, int):
            return False

        if 字符数量 < 0:
            return False

        return 字符串[:字符数量]
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：取左侧3个字符 =====")
    print("结果:", 从左往右取("abcdef", 3))

    print("\n===== 示例2：字符数量超过文本长度 =====")
    print("结果:", 从左往右取("abc", 10))

    print("\n===== 示例3：字符数量为0 =====")
    print("结果:", 从左往右取("abcdef", 0))

    print("\n===== 示例4：字符数量为负数 =====")
    print("结果:", 从左往右取("abcdef", -1))

    print("\n===== 示例5：参数类型错误 =====")
    print("结果:", 从左往右取(["a", "b"], 1))

    print("\n===== 示例6：应用场景-取订单号前缀 =====")
    订单号 = "ORDER-20260422-001"
    print("前缀:", 从左往右取(订单号, 5))
