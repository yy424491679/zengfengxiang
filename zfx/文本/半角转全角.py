_转换表 = {码点: 码点 + 0xFEE0 for 码点 in range(0x21, 0x7F)}
_转换表[0x20] = 0x3000


def 半角转全角(文本: str) -> str:
    """将可打印 ASCII 字母、数字、标点和普通空格转换为全角。

    功能说明:
        制表符、换行和半角假名等其他字符保留原样。

    Args:
        文本 (str): 需要处理的原始字符串。

    Returns:
        str: 转换后的字符串，控制字符及汉字保持原样。

    Raises:
        TypeError: 文本必须是字符串。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    return 文本.translate(_转换表)


if __name__ == "__main__":
    # 示例1：转换数字和字母
    print(半角转全角("AB12"))

    # 示例2：转换标点和空格
    print(repr(半角转全角("[A B]")))

    # 示例3：保留中文和制表符
    print(repr(半角转全角("中\tA")))

    # 示例4：空文本
    print(repr(半角转全角("")))

    # 示例5：数字需先转换为字符串
    try:
        半角转全角(12)
    except TypeError as 错误:
        print(错误)

    # 示例6：生成使用全角编号的公告列表
    for 编号, 名称 in enumerate(["领取材料", "核对数量"], start=1):
        print(半角转全角(f"({编号})"), 名称)
