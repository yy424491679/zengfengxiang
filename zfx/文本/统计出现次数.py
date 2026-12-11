import re


def 统计出现次数(文本: str, 查找内容: str, *, 允许重叠: bool = False,
           忽略大小写: bool = False) -> int:
    """数出一段普通文字在原文里出现多少次，没有命中返回 0。

    功能说明:
        只计数，不保存位置列表。

        默认各次匹配互不重叠。开启 允许重叠 后，“aaa”里能找到两处“aa”。
        查找内容不能为空。忽略大小写沿用 查找位置 的 Unicode 规则。

    Args:
        文本 (str): 需要处理的原始字符串。
        查找内容 (str): 要按字面匹配的非空字符串。
        允许重叠 (bool): 是否计入相互重叠的匹配，例如“aaa”中的两个“aa”。
        忽略大小写 (bool): 是否在匹配时忽略字母大小写。

    Returns:
        int: 匹配次数；没有匹配时为 0。

    Raises:
        TypeError: 文本和查找内容必须是字符串；允许重叠、忽略大小写应为布尔值。
        ValueError: 查找内容不能为空串。
    """
    if not isinstance(文本, str) or not isinstance(查找内容, str):
        raise TypeError("文本和查找内容必须是字符串")
    if not 查找内容:
        raise ValueError("查找内容不能为空串")
    if type(允许重叠) is not bool or type(忽略大小写) is not bool:
        raise TypeError("允许重叠、忽略大小写应为布尔值")
    if not 允许重叠 and not 忽略大小写:
        return 文本.count(查找内容)
    字面模式 = re.escape(查找内容)
    if 允许重叠:
        字面模式 = f"(?={字面模式})"
    匹配项 = re.finditer(字面模式, 文本, re.IGNORECASE if 忽略大小写 else 0)
    return sum(1 for _ in 匹配项)


if __name__ == "__main__":


    # 示例1：普通计数
    print(统计出现次数("甲乙甲乙", "甲"))

    # 示例2：允许重叠
    print(统计出现次数("ababa", "aba", 允许重叠=True))

    # 示例3：找不到时为零
    print(统计出现次数("", "甲"))

    # 示例4：忽略大小写
    print(统计出现次数("WARN warn", "Warn", 忽略大小写=True))

    # 示例5：空关键词无效
    try:
        统计出现次数("正文", "")
    except ValueError as 错误:
        print(错误)

    # 示例6：分文件统计失败次数
    日志集 = {"日报": "失败，重试成功", "夜报": "失败，重试失败"}
    统计 = {名称: 统计出现次数(内容, "失败") for 名称, 内容 in 日志集.items()}
    print(统计, "合计", sum(统计.values()))
