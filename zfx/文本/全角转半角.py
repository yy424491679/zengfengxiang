_转换表 = {码点: 码点 - 0xFEE0 for 码点 in range(0xFF01, 0xFF5F)}
_转换表[0x3000] = 0x20


def 全角转半角(文本: str) -> str:
    """将全角英文字母、数字、ASCII 对应标点和全角空格转换为半角。

    功能说明:
        汉字、中文句号、假名等其他字符保留原样。

    Args:
        文本 (str): 需要处理的原始字符串。

    Returns:
        str: 转换后的字符串，非目标字符保持原样。

    Raises:
        TypeError: 文本必须是字符串。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    return 文本.translate(_转换表)


if __name__ == "__main__":
    # 示例1：英文字母与数字
    print(全角转半角("ＡＢ１２"))

    # 示例2：全角标点和空格
    print(repr(全角转半角("！　？")))

    # 示例3：汉字和假名原样保留
    print(全角转半角("中文。カｶ") == "中文。カｶ")

    # 示例4：空文本仍为空
    print(repr(全角转半角("")))

    # 示例5：参数类型错误
    try:
        全角转半角(123)
    except TypeError as 错误:
        print(错误)

    # 示例6：把手工输入的货号转为可比较的形式
    录入 = ["Ａ－１２", "A-12", "Ｂ－２"]
    货号 = {全角转半角(项) for 项 in 录入}
    print(sorted(货号))
