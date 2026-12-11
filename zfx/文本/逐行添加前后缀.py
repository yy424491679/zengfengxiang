def 逐行添加前后缀(文本: str, 前缀: str = "", 后缀: str = "", *, 跳过空行: bool = False) -> str:
    """在每一行的内容两侧加上文字，返回新文本，原有换行符、混合换行和末尾换行均保留。

    功能说明:
        空文本返回空字符串；结尾的单个换行符不产生新行。默认装饰空行，跳过空行=True 时空行的换行符仍然保留。

    Args:
        文本 (str): 需要处理的原始字符串。
        前缀 (str): 放到每行内容前面的文本。
        后缀 (str): 放到每行内容末尾、换行之前的文本。
        跳过空行 (bool): 是否让空行保留原样，不为它添加前后缀。

    Returns:
        str: 添加前后缀后的全文，原有换行符保持不变。

    Raises:
        TypeError: 文本、前缀和后缀必须是字符串；跳过空行必须是布尔值。
    """
    if not all(isinstance(值, str) for 值 in (文本, 前缀, 后缀)):
        raise TypeError("文本、前缀和后缀必须是字符串")
    if type(跳过空行) is not bool:
        raise TypeError("跳过空行必须是布尔值")
    结果 = []
    for 行段 in 文本.splitlines(keepends=True):
        内容 = 行段.rstrip("\r\n\v\f\x1c\x1d\x1e\x85\u2028\u2029")
        if 跳过空行 and not 内容:
            结果.append(行段)
        else:
            换行符 = 行段[len(内容):]
            结果.append(前缀 + 内容 + 后缀 + 换行符)
    return "".join(结果)


if __name__ == "__main__":
    # 示例1：给各行加编号标记
    print(逐行添加前后缀("甲\n乙", "• "))

    # 示例2：只加后缀
    print(逐行添加前后缀("上午\n下午", 后缀="班"))

    # 示例3：保留原有的末尾换行
    print(repr(逐行添加前后缀("甲\r\n乙\n", "[", "]")))

    # 示例4：空文本仍为空
    print(repr(逐行添加前后缀("", "> ")))

    # 示例5：拒绝错误的前缀类型
    try:
        逐行添加前后缀("甲", 3)
    except TypeError as 错误:
        print(错误)

    # 示例6：转换为待办清单，保留原分段
    待办 = "核对订单\r\n\r\n发送回单\n"
    清单 = 逐行添加前后缀(待办, "- [ ] ", 跳过空行=True)
    print(清单, end="")
