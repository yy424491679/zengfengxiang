import re


def 查找位置(文本: str, 查找内容: str, 起始位置: int = 0, *, 忽略大小写: bool = False) -> int:
    """从指定位置往后找一段普通文字，返回它在原文中的第一个字符下标。

    功能说明:
        没找到返回 -1。

        下标从 0 开始，负数表示从末尾倒数，例如 -1 表示最后一个字符。查找内容不能为空串。
        忽略大小写按 Python 正则的 Unicode 大小写规则逐字符匹配，保留原文下标。
        不进行 Unicode 规范化或多字符展开，例如 ß 不会被当作 ss。

    Args:
        文本 (str): 需要处理的原始字符串。
        查找内容 (str): 要按字面匹配的非空字符串。
        起始位置 (int): 从原文的哪个字符下标开始寻找；首字符下标为 0。
        忽略大小写 (bool): 是否在匹配时忽略字母大小写。

    Returns:
        int: 首个匹配的起始下标；没有找到时为 -1。

    Raises:
        TypeError: 文本和查找内容必须是字符串；起始位置应为整数，忽略大小写应为布尔值。
        ValueError: 查找内容不能为空串。
    """
    if not isinstance(文本, str) or not isinstance(查找内容, str):
        raise TypeError("文本和查找内容必须是字符串")
    if not 查找内容:
        raise ValueError("查找内容不能为空串")
    if type(起始位置) is not int or type(忽略大小写) is not bool:
        raise TypeError("起始位置应为整数，忽略大小写应为布尔值")
    if not 忽略大小写:
        return 文本.find(查找内容, 起始位置)
    if 起始位置 < 0:
        起始位置 = max(0, len(文本) + 起始位置)
    if 起始位置 >= len(文本):
        return -1
    匹配 = re.compile(re.escape(查找内容), re.IGNORECASE).search(文本, 起始位置)
    return 匹配.start() if 匹配 is not None else -1


if __name__ == "__main__":


    # 示例1：首字符也能命中
    print(查找位置("春夏秋冬", "春"))

    # 示例2：从指定下标查找下一项
    print(查找位置("上架 / 下架 / 上架", "上架", 1))

    # 示例3：负下标与空原文
    print(查找位置("A.B.C", ".", -2), 查找位置("", "."))

    # 示例4：忽略大小写仍能正确对齐原文
    print(查找位置("İ书A", "a", 忽略大小写=True))

    # 示例5：拒绝空查找内容
    try:
        查找位置("abc", "")
    except ValueError as 错误:
        print(错误)

    # 示例6：从日志中取首次错误后面的说明
    行 = "09:30 INFO 就绪 09:32 ERROR 磁盘已满"
    标记 = "error "
    位置 = 查找位置(行, 标记, 忽略大小写=True)
    if 位置 != -1:
        print(行[位置 + len(标记):])
