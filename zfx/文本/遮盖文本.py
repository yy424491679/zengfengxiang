def 遮盖文本(文本: str, 保留开头: int = 0, 保留结尾: int = 0, *, 遮盖符: str = "*") -> str:
    """功能说明:
        用指定字符遮住文本中段，只显示所选长度的开头和结尾，默认全部遮盖。
        首尾数量之和大于或等于文本长度时全部遮盖，避免短编号意外完整显示。空串返回空串。
        数量按 Python 字符串长度计算；遮盖符必须是一个字符。返回值长度与原文一致。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    for 项目, 数量 in (("保留开头", 保留开头), ("保留结尾", 保留结尾)):
        if isinstance(数量, bool) or not isinstance(数量, int):
            raise TypeError(f"{项目}必须是整数")
        if 数量 < 0:
            raise ValueError(f"{项目}不能小于零")
    if not isinstance(遮盖符, str):
        raise TypeError("遮盖符必须是字符串")
    if len(遮盖符) != 1:
        raise ValueError("遮盖符必须恰好是一个字符")
    隐藏数 = len(文本) - 保留开头 - 保留结尾
    if 隐藏数 <= 0:
        return 遮盖符 * len(文本)
    后段 = 文本[len(文本) - 保留结尾:]
    return 文本[:保留开头] + 遮盖符 * 隐藏数 + 后段


if __name__ == "__main__":
    # 示例1：默认整段遮盖
    print(遮盖文本("ABC-99"))

    # 示例2：保留首尾
    print(遮盖文本("13812345678", 3, 4))

    # 示例3：换用另一个遮盖字符
    print(遮盖文本("AB-1234", 2, 遮盖符="●"))

    # 示例4：短值无法留下中间部分时全部遮盖
    print(遮盖文本("AB", 1, 1))

    # 示例5：拒绝负数
    try:
        遮盖文本("ABC", -1)
    except ValueError as 错误:
        print(错误)

    # 示例6：把订单联系电话转换成客服列表的展示文字
    for 订单, 联系电话 in [("A01", "13812345678"), ("A02", "12")]:
        print(订单, 遮盖文本(联系电话, 保留开头=3, 保留结尾=4))
