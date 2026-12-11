from collections.abc import Iterable
import re


def 多分隔符拆分(文本: str, 分隔符: str | Iterable[str], *, 保留空项: bool = False,
          最多拆分次数: int | None = None) -> list[str]:
    """用一种或多种字面分隔符切开文本，返回各部分的字符串列表。

    功能说明:
        分隔符传字符串表示一个完整分隔符，也可传多个分隔符组成的列表。遇到重叠分隔符时先匹配最长的一个。
        默认丢弃空项，可用 保留空项=True 留下首尾及相邻分隔符产生的空串。不会删除各部分的空格。
        最多拆分次数按实际匹配计数；None 表示不限，0 表示不拆分。空分隔符或空分隔符集合抛出 ValueError。

    Args:
        文本 (str): 需要处理的原始字符串。
        分隔符 (str | Iterable[str]): 切分相邻内容时使用的分隔文字。
        保留空项 (bool): 是否保留相邻分隔符或首尾分隔符产生的空字符串。
        最多拆分次数 (int | None): 最多允许切开多少次；None 表示不限制。

    Returns:
        list[str]: 按原顺序切出的各段文本。

    Raises:
        TypeError: 文本必须是字符串；保留空项必须是布尔值。
        ValueError: 请至少指定一个非空字符串分隔符；最多拆分次数必须是非负整数或 None。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    选项 = [分隔符] if isinstance(分隔符, str) else list(分隔符)
    if not 选项 or any(not isinstance(项, str) or not 项 for 项 in 选项):
        raise ValueError("请至少指定一个非空字符串分隔符")
    if type(保留空项) is not bool:
        raise TypeError("保留空项必须是布尔值")
    if 最多拆分次数 is not None and (type(最多拆分次数) is not int or 最多拆分次数 < 0):
        raise ValueError("最多拆分次数必须是非负整数或 None")
    if 最多拆分次数 == 0:
        部分 = [文本]
    else:
        顺序 = sorted(set(选项), key=len, reverse=True)
        模式 = "|".join(re.escape(项) for 项 in 顺序)
        部分 = re.split(模式, 文本, maxsplit=最多拆分次数 or 0)
    return 部分 if 保留空项 else [项 for 项 in 部分 if 项]


if __name__ == "__main__":
    # 示例1：中英文逗号混排
    print(多分隔符拆分("甲，乙,丙", ["，", ","]))

    # 示例2：字符串表示完整分隔符
    print(多分隔符拆分("华北::甲", "::"))

    # 示例3：保留连续和结尾的空字段
    print(多分隔符拆分("甲||乙|", "|", 保留空项=True))

    # 示例4：只拆分一次
    print(多分隔符拆分("甲/乙/丙", "/", 最多拆分次数=1))

    # 示例5：拒绝空分隔符
    try:
        多分隔符拆分("甲乙", "")
    except ValueError as 错误:
        print(错误)

    # 示例6：从手工填写的标签中整理唯一名称
    标签 = 多分隔符拆分(" 科技；小说,科技， 历史", ["；", ",", "，"])
    print(list(dict.fromkeys(项.strip() for 项 in 标签)))
