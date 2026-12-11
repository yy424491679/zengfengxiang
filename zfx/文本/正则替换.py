import re


def 正则替换(文本: str, 表达式: str, 替换为: str, *, 最大替换次数: int | None = None,
         忽略大小写: bool = False, 多行: bool = False, 跨行: bool = False) -> str:
    r"""用同一条正则规则替换原文中的匹配部分。

    功能说明:
        替换文字可用 \g<1> 或 \g<组名> 引用捕获的内容。

        最大替换次数=None 替换所有命中，0 保留原文，正整数表示最多替换多少次。空替换串表示删除。
        空表达式也有效，会匹配字符间的位置。多行影响行首行尾，跨行允许点号匹配换行。
        表达式或替换模板无效会抛出异常。纯字面量的多词替换可用 批量替换。

    Args:
        文本 (str): 需要处理的原始字符串。
        表达式 (str): Python 正则表达式，用于指定匹配规则。
        替换为 (str): 替换模板，可通过分组引用使用原匹配内容。
        最大替换次数 (int | None): 总共最多替换多少次；None 表示不限，0 表示保留原文。
        忽略大小写 (bool): 是否在匹配时忽略字母大小写。
        多行 (bool): 是否让 ^ 和 $ 匹配每一行的开头和结尾。
        跨行 (bool): 是否让正则表达式中的点号也匹配换行符。

    Returns:
        str: 将匹配部分换成指定文字后的完整文本。

    Raises:
        TypeError: 文本、表达式和替换为都必须是字符串；忽略大小写、多行、跨行应为布尔值；最大替换次数应为整数或 None。
        ValueError: 最大替换次数不能是负数。
    """
    if not all(isinstance(值, str) for 值 in (文本, 表达式, 替换为)):
        raise TypeError("文本、表达式和替换为都必须是字符串")
    if 最大替换次数 is not None:
        if type(最大替换次数) is not int:
            raise TypeError("最大替换次数应为整数或 None")
        if 最大替换次数 < 0:
            raise ValueError("最大替换次数不能是负数")
    if not all(type(值) is bool for 值 in (忽略大小写, 多行, 跨行)):
        raise TypeError("忽略大小写、多行、跨行应为布尔值")
    标志 = (re.IGNORECASE if 忽略大小写 else 0) | (re.MULTILINE if 多行 else 0) | (re.DOTALL if 跨行 else 0)
    模式 = re.compile(表达式, 标志)
    # 零上限也让 re 校验捕获组引用；负 count 表示不执行任何替换。
    if 最大替换次数 == 0:
        return 模式.sub(替换为, 文本, count=-1)
    上限 = 0 if 最大替换次数 is None else min(最大替换次数, 2 * len(文本) + 1)
    return 模式.sub(替换为, 文本, count=上限)


if __name__ == "__main__":


    # 示例1：替换所有连续数字
    print(正则替换("A12 B34", r"\d+", "#"))

    # 示例2：按组号调整日期格式
    print(正则替换("2026/12", r"(\d{4})/(\d{2})", r"\g<1>年\g<2>月"))

    # 示例3：只改第一处
    print(正则替换("error error", "error", "警告", 最大替换次数=1))

    # 示例4：删除和零上限
    print(正则替换("a1b2", r"\d", ""), 正则替换("a1", r"\d", "", 最大替换次数=0))

    # 示例5：找不到所引用的分组
    try:
        正则替换("abc", "(a)", r"\g<2>")
    except re.error as 错误:
        print(错误)

    # 示例6：掩去日志中会员号的中间段，保留前后编号供核对
    日志 = "会员AB-1234-89 核对完成，会员CD-5600-10 待核对"
    规则 = r"(?P<前缀>[A-Z]{2})-\d{4}-(?P<尾号>\d{2})"
    print(正则替换(日志, 规则, r"\g<前缀>-****-\g<尾号>"))
