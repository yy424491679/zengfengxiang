def 按行去重(文本: str, *, 区分大小写: bool = True, 忽略首尾空白: bool = False) -> list[str]:
    """重复行只保留首次出现的那一行，按原始顺序返回列表。

    功能说明:
        空行也只保留第一次。
        行按 str.splitlines() 分开，去掉换行符；空文本没有行，结尾的单个换行符不额外产生一行。
        默认逐字符区分行。忽略首尾空白和忽略大小写只改变比较用的键，返回的行使用第一次出现的原文。

    Args:
        文本 (str): 需要处理的原始字符串。
        区分大小写 (bool): 比较时是否将大小写不同的字母视为不同。
        忽略首尾空白 (bool): 判断两行是否相同时忽略两端空白；保留的原文不受影响。

    Returns:
        list[str]: 按第一次出现顺序保留的原始行，不带行末换行。

    Raises:
        TypeError: 文本必须是字符串；区分大小写和忽略首尾空白必须是布尔值。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    if type(区分大小写) is not bool or type(忽略首尾空白) is not bool:
        raise TypeError("区分大小写和忽略首尾空白必须是布尔值")
    已见 = set()
    结果 = []
    for 行 in 文本.splitlines():
        键 = 行.strip() if 忽略首尾空白 else 行
        if not 区分大小写:
            键 = 键.casefold()
        if 键 not in 已见:
            已见.add(键)
            结果.append(行)
    return 结果


if __name__ == "__main__":
    # 示例1：去掉完全相同的行
    print(按行去重("甲\n乙\n甲"))

    # 示例2：一组空行只保留一次
    print(按行去重("\n\n甲\n\n"))

    # 示例3：只在比较时忽略空白
    print(按行去重(" 甲\n甲", 忽略首尾空白=True))

    # 示例4：空文本是空列表
    print(按行去重(""))

    # 示例5：提示错误开关
    try:
        按行去重("甲", 区分大小写="否")
    except TypeError as 错误:
        print(错误)

    # 示例6：合并人工登记的书号并保留首个写法
    清单 = " A-02 \na-02\nB-07\nb-07"
    书号列表 = 按行去重(清单, 区分大小写=False, 忽略首尾空白=True)
    print("待核对", len(书号列表), 书号列表)
