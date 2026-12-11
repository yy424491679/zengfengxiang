def 按UTF8字节分段(内容: str, 每段字节数: int) -> list[str]:
    """按 UTF-8 字节上限把文本分成几段，保证每段都能单独编码，还原时按顺序拼接即可。

    功能说明:
        每次至少要能放下一个完整的 Unicode 码点。单个字符就超过预算时抛出 ValueError，
        空文本返回空列表。组合表情可能含多个码点；需要保持整行时应按行拆分。

    Args:
        内容 (str): 要统计或拆分的原始文本。
        每段字节数 (int): 每一段编码为 UTF-8 后允许的最大字节数。

    Returns:
        list[str]: 按原顺序排列、分别满足字节上限的文本片段。

    Raises:
        TypeError: 内容须为字符串。
        ValueError: 每段字节数须为正整数。
    """
    if not isinstance(内容, str):
        raise TypeError("内容须为字符串")
    if type(每段字节数) is not int or 每段字节数 < 1:
        raise ValueError("每段字节数须为正整数")
    各段 = []
    开头 = 已用 = 0
    for 位置, 字符 in enumerate(内容):
        大小 = len(字符.encode("utf-8"))
        if 大小 > 每段字节数:
            raise ValueError(f"第 {位置 + 1} 个字符需要 {大小} 个字节，已经超过每段预算")
        if 已用 + 大小 > 每段字节数:
            各段.append(内容[开头:位置])
            开头, 已用 = 位置, 0
        已用 += 大小
    if 已用:
        各段.append(内容[开头:])
    return 各段


if __name__ == "__main__":
    # 示例1：每段最多三个字节
    print(按UTF8字节分段("abcdefg", 3))
    # 示例2：中英文的字节开销不同
    print(按UTF8字节分段("中A国B", 4))
    # 示例3：空字符串
    print(按UTF8字节分段("", 3))
    # 示例4：正好装进一个表情
    print(按UTF8字节分段("🙂A", 4))
    # 示例5：一个汉字也放不下时报告原因
    try:
        按UTF8字节分段("书", 2)
    except ValueError as 错误:
        print(错误)
    # 示例6：生成可按顺序重新拼接的消息片段
    内容 = "今晚更新🙂请稍候"
    分段 = 按UTF8字节分段(内容, 8)
    for 序号, 片段 in enumerate(分段, 1):
        print(序号, len(片段.encode("utf-8")), 片段)
    print("重组一致", "".join(分段) == 内容)
