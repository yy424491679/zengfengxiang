def 截断文本(文本: str, 最大长度: int, 省略号: str = "…") -> str:
    """限制字符串长度，只有内容放不下时才截断并添加省略号。

    功能说明:
        最大长度包含省略号。
        上限小于省略号长度时保留省略号的前几个字符；上限为 0 返回空串。传空省略号可直接截断。
        长度按 Unicode 码点计算，与 Python 的 len 一致，组合表情可能被拆开。

    Args:
        文本 (str): 需要处理的原始字符串。
        最大长度 (int): 处理后允许的最大字符数，包含显示的省略号。
        省略号 (str): 截断时追加到末尾的文字；空字符串表示直接截断。

    Returns:
        str: 长度不超过上限的字符串，原文能放下时保留原文。

    Raises:
        TypeError: 文本必须是字符串；最大长度必须是整数；省略号必须是字符串。
        ValueError: 最大长度不能小于零。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    if isinstance(最大长度, bool) or not isinstance(最大长度, int):
        raise TypeError("最大长度必须是整数")
    if 最大长度 < 0:
        raise ValueError("最大长度不能小于零")
    if not isinstance(省略号, str):
        raise TypeError("省略号必须是字符串")
    if len(文本) <= 最大长度:
        return 文本
    保留数 = max(0, 最大长度 - len(省略号))
    return 文本[:保留数] + 省略号[:最大长度]


if __name__ == "__main__":
    # 示例1：缩短中文标题
    print(截断文本("本月采购清单", 4))

    # 示例2：长度刚好时保留原文
    print(截断文本("订单", 2))

    # 示例3：省略号也占用长度
    print(截断文本("abcdef", 2, "..."))

    # 示例4：不需要省略号时传空串
    print(截断文本("abcdef", 3, ""))

    # 示例5：最大长度不能为负数
    try:
        截断文本("标题", -1)
    except ValueError as 错误:
        print(错误)

    # 示例6：给订单列表生成短标题，保留完整标题供详情页读取
    for 标题 in ["茶", "特级乌龙茶礼盒装"]:
        print({"列表标题": 截断文本(标题, 5), "完整标题": 标题})
