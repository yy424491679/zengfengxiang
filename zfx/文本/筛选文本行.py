from collections.abc import Iterable


def 筛选文本行(文本: str, 关键词: str | Iterable[str], *, 排除: bool = False,
         区分大小写: bool = True) -> list[str]:
    """按行寻找包含任意关键词的内容，依原顺序返回命中的原始行。

    功能说明:
        排除=True 返回未命中的行。
        行按 str.splitlines() 分开，去掉换行符；空文本没有行，结尾的单个换行符不额外产生一行。
        关键词可为一个字符串或多个关键词的可迭代对象；空集合不匹配任何行，空关键词会抛出 ValueError。
        区分大小写=False 使用 Unicode casefold 比较，返回行保留原大小写和空格。

    Args:
        文本 (str): 需要处理的原始字符串。
        关键词 (str | Iterable[str]): 一段文字或一组文字，命中任意一项即符合条件。
        排除 (bool): 为 True 时返回没有命中任何关键词的行。
        区分大小写 (bool): 比较时是否将大小写不同的字母视为不同。

    Returns:
        list[str]: 符合筛选条件的原始行列表，不含行末换行。

    Raises:
        TypeError: 文本必须是字符串；排除和区分大小写必须是布尔值。
        ValueError: 关键词必须为非空字符串。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    if type(排除) is not bool or type(区分大小写) is not bool:
        raise TypeError("排除和区分大小写必须是布尔值")
    词表 = [关键词] if isinstance(关键词, str) else list(关键词)
    if any(not isinstance(词, str) or not 词 for 词 in 词表):
        raise ValueError("关键词必须为非空字符串")
    if not 区分大小写:
        词表 = [词.casefold() for 词 in 词表]
    结果 = []
    for 行 in 文本.splitlines():
        用于比较 = 行 if 区分大小写 else 行.casefold()
        命中 = any(词 in 用于比较 for 词 in 词表)
        if 命中 != 排除:
            结果.append(行)
    return 结果


if __name__ == "__main__":
    # 示例1：按一个关键词筛行
    print(筛选文本行("图书到货\n货单已签\n待盘点", "货"))

    # 示例2：命中任意一个词
    print(筛选文本行("甲班\n乙班\n丙班", ["甲", "丙"]))

    # 示例3：保留未命中的行
    print(筛选文本行("完成\n取消\n待审", "取消", 排除=True))

    # 示例4：空条件不命中
    print(筛选文本行("订单\n", []))

    # 示例5：空关键词需要修正
    try:
        筛选文本行("内容", "")
    except ValueError as 错误:
        print(错误)

    # 示例6：从混合日志挑出要复核的记录
    日志 = "info 开始\nWARN 缺货\nError 页数为空\ninfo 结束"
    for 记录 in 筛选文本行(日志, ["warn", "error"], 区分大小写=False):
        print("待复核", 记录)
