import re


def 查找全部位置(文本: str, 查找内容: str, *, 允许重叠: bool = False,
           忽略大小写: bool = False) -> list[int]:
    """依出现顺序列出普通文字在原文中的所有起始下标，从 0 计数。

    功能说明:
        没有命中返回 []。

        默认从一次命中的末尾继续。允许重叠=True 时，从命中起点的下一个字符继续。
        查找内容不能为空。大小写规则同 查找位置，结果可直接用于切片原文。

    Args:
        文本 (str): 需要处理的原始字符串。
        查找内容 (str): 要按字面匹配的非空字符串。
        允许重叠 (bool): 是否计入相互重叠的匹配，例如“aaa”中的两个“aa”。
        忽略大小写 (bool): 是否在匹配时忽略字母大小写。

    Returns:
        list[int]: 所有匹配的起始下标；下标从 0 开始，没有匹配时为空列表。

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
    字面模式 = re.escape(查找内容)
    if 允许重叠:
        字面模式 = f"(?={字面模式})"
    匹配项 = re.finditer(字面模式, 文本, re.IGNORECASE if 忽略大小写 else 0)
    return [命中.start() for 命中 in 匹配项]


if __name__ == "__main__":


    # 示例1：多个命中
    print(查找全部位置("红黄红蓝", "红"))

    # 示例2：默认不重叠
    print(查找全部位置("aaaa", "aa"))

    # 示例3：允许重叠
    print(查找全部位置("aaaa", "aa", 允许重叠=True))

    # 示例4：无匹配返回空列表
    print(查找全部位置("", "!" ))

    # 示例5：拒绝空关键词
    try:
        查找全部位置("123", "")
    except ValueError as 错误:
        print(错误)

    # 示例6：标出日志中所有警告的原始位置
    日志 = "İ读取 WARN; 已重试 warn"
    for 下标 in 查找全部位置(日志, "warn", 忽略大小写=True):
        print(下标, 日志[下标:下标 + 4])
