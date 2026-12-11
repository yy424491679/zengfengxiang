from unicodedata import normalize


def 规范化字符(文本: str, 形式: str = "NFC") -> str:
    """按 Unicode 规范化规则处理字符串。

    功能说明:
        默认 NFC 会尽可能将组合字符合为预组合形式，例如把 e 加组合重音写成 é。
        可传 NFC、NFD、NFKC 或 NFKD，大小写均可。后两种还会转换兼容字符，例如将圈号 ① 变成 1。
        返回新文本；不进行大小写转换、去空格或翻译。

    Args:
        文本 (str): 需要处理的原始字符串。
        形式 (str): Unicode 的规范化形式，可选 NFC、NFD、NFKC、NFKD。

    Returns:
        str: 按选定 Unicode 形式规范化后的文本。

    Raises:
        TypeError: 文本必须是字符串；形式必须是字符串。
        ValueError: 形式应为 NFC、NFD、NFKC 或 NFKD。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    if not isinstance(形式, str):
        raise TypeError("形式必须是字符串")
    形式 = 形式.upper()
    if 形式 not in ("NFC", "NFD", "NFKC", "NFKD"):
        raise ValueError("形式应为 NFC、NFD、NFKC 或 NFKD")
    return normalize(形式, 文本)


if __name__ == "__main__":
    # 示例1：归一化看起来相同的文字
    print(规范化字符("e\u0301") == "é")

    # 示例2：分解为基础字符与组合标记
    print([hex(ord(字)) for 字 in 规范化字符("é", "NFD")])

    # 示例3：兼容规范化会影响圈号和全角字符
    print(规范化字符("①Ａ", "nfkc"))

    # 示例4：空文本
    print(repr(规范化字符("", "NFKD")))

    # 示例5：无效形式会抛出异常
    try:
        规范化字符("订单", "拼音")
    except ValueError as 错误:
        print(错误)

    # 示例6：根据规范化后的键合并同名标签
    标签次数 = {}
    for 标签 in ["café", "cafe\u0301", "茶"]:
        键 = 规范化字符(标签)
        标签次数[键] = 标签次数.get(键, 0) + 1
    print(标签次数)
