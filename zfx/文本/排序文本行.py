import re


def 排序文本行(文本: str, *, 降序: bool = False, 区分大小写: bool = True,
         数字自然排序: bool = False) -> list[str]:
    """对文本各行进行稳定排序，返回原样的行列表。

    功能说明:
        相同排序键保持原有先后关系。
        行按 str.splitlines() 分开，去掉换行符；空文本没有行，结尾的单个换行符不额外产生一行。
        默认按 Unicode 字符顺序升序；可选择降序或忽略大小写。数字自然排序会把相邻的半角数字视为非负整数，
        例如“图2”排在“图10”之前，02 和 2 排序键相同。小数点和正负号都当作普通字符。

    Args:
        文本 (str): 需要处理的原始字符串。
        降序 (bool): 为 True 时从大到小排列。
        区分大小写 (bool): 比较时是否将大小写不同的字母视为不同。
        数字自然排序 (bool): 是否按连续数字的数值排序，例如将“第2行”排在“第10行”前。

    Returns:
        list[str]: 按指定顺序排列的原始行，不带行末换行。

    Raises:
        TypeError: 文本必须是字符串；降序、区分大小写和数字自然排序必须是布尔值。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    if any(type(开关) is not bool for 开关 in (降序, 区分大小写, 数字自然排序)):
        raise TypeError("降序、区分大小写和数字自然排序必须是布尔值")

    def 排序键(行):
        行 = 行 if 区分大小写 else 行.casefold()
        if not 数字自然排序:
            return 行
        分段 = re.split(r"([0-9]+)", 行)
        键 = []
        for 下标, 段 in enumerate(分段):
            if 下标 % 2:
                数字 = 段.lstrip("0") or "0"
                键.append((len(数字), 数字))
            else:
                键.append(段)
        return 键

    return sorted(文本.splitlines(), key=排序键, reverse=降序)


if __name__ == "__main__":
    # 示例1：按字母顺序排列
    print(排序文本行("c\na\nb"))

    # 示例2：降序排列
    print(排序文本行("a\nb", 降序=True))

    # 示例3：保留空行
    print(排序文本行("b\n\na\n"))

    # 示例4：忽略大小写时保留原文
    print(排序文本行("a\nA\nB", 区分大小写=False))

    # 示例5：识别无效的排序开关
    try:
        排序文本行("甲", 降序=1)
    except TypeError as 错误:
        print(错误)

    # 示例6：按实际序号显示扫描页
    扫描件 = "扫描12.png\n扫描3.png\n扫描01.png"
    for 页码, 文件名 in enumerate(排序文本行(扫描件, 数字自然排序=True), 1):
        print(页码, 文件名)
