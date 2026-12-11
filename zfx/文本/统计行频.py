def 统计行频(文本: str, *, 忽略空行: bool = False, 区分大小写: bool = True) -> dict[str, int]:
    """统计每一行出现的次数，按首次出现的顺序返回“行文本 → 次数”字典。

    功能说明:
        行按 str.splitlines() 分开，去掉换行符；空文本没有行，结尾的单个换行符不额外产生一行。
        忽略空行=True 只跳过真正没有字符的行，纯空格行仍会计数。忽略大小写时用首次出现的原文作为输出键。

    Args:
        文本 (str): 需要处理的原始字符串。
        忽略空行 (bool): 是否排除长度为零的行；只含空格的行仍算一行。
        区分大小写 (bool): 比较时是否将大小写不同的字母视为不同。

    Returns:
        dict[str, int]: 以首次出现的行文本为键、出现次数为值的字典。

    Raises:
        TypeError: 文本必须是字符串；忽略空行和区分大小写必须是布尔值。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    if type(忽略空行) is not bool or type(区分大小写) is not bool:
        raise TypeError("忽略空行和区分大小写必须是布尔值")
    次数 = {}
    首次写法 = {}
    for 行 in 文本.splitlines():
        if 忽略空行 and not 行:
            continue
        键 = 行 if 区分大小写 else 首次写法.setdefault(行.casefold(), 行)
        次数[键] = 次数.get(键, 0) + 1
    return 次数


if __name__ == "__main__":
    # 示例1：统计出现次数
    print(统计行频("甲\n乙\n甲"))

    # 示例2：空文本
    print(统计行频(""))

    # 示例3：保留或跳过空行
    print(统计行频("\n \n\n", 忽略空行=True))

    # 示例4：统一大小写分组
    print(统计行频("OK\nok", 区分大小写=False))

    # 示例5：发现输入格式错误
    try:
        统计行频(["甲"])
    except TypeError as 错误:
        print(错误)

    # 示例6：找出重复出现最多的工单状态
    记录 = "完成\n待处理\n完成\n复核"
    频数 = 统计行频(记录)
    最多 = max(频数, key=频数.get)
    print("最常见", 最多, 频数[最多])
