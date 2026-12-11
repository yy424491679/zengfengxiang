def 按长度分块(文本: str, 长度: int, *, 保留不足一块: bool = True) -> list[str]:
    """从左到右按固定字符数切块并返回列表。

    功能说明:
        长度为正整数；默认保留尾部不足一块的内容。
        空文本返回空列表。长度按 Python 字符（Unicode 码点）计算；组合字和复杂表情可能拆开。

    Args:
        文本 (str): 需要处理的原始字符串。
        长度 (int): 每一块中包含的字符数，须为正整数。
        保留不足一块 (bool): 是否保留末尾不足指定长度的短块。

    Returns:
        list[str]: 按原文顺序切出的字符串列表。

    Raises:
        TypeError: 文本必须是字符串；保留不足一块必须是布尔值。
        ValueError: 长度必须是正整数。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    if type(长度) is not int or 长度 <= 0:
        raise ValueError("长度必须是正整数")
    if type(保留不足一块) is not bool:
        raise TypeError("保留不足一块必须是布尔值")
    结束 = len(文本) if 保留不足一块 else len(文本) - len(文本) % 长度
    return [文本[起点:起点 + 长度] for 起点 in range(0, 结束, 长度)]


if __name__ == "__main__":
    # 示例1：每两个字符一组
    print(按长度分块("甲乙丙丁", 2))

    # 示例2：尾块默认保留
    print(按长度分块("ABCDE", 2))

    # 示例3：忽略不足一块的末尾
    print(按长度分块("ABCDE", 2, 保留不足一块=False))

    # 示例4：空文本
    print(按长度分块("", 3))

    # 示例5：检查错误长度
    try:
        按长度分块("ABC", 0)
    except ValueError as 错误:
        print(错误)

    # 示例6：按组显示会员编号
    编号 = "202601150138"
    分组 = 按长度分块(编号, 4)
    print("会员编号", "-".join(分组))
