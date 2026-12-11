import re


_行边界 = re.compile(r"\r\n|[\n\r\v\f\x1c-\x1e\x85\u2028\u2029]")


def 整理空白(文本: str, *, 保留分行: bool = False) -> str:
    """把连续的空格、制表符和其他 Unicode 空白压成一个半角空格，同时去掉首尾空白。

    功能说明:
        默认整理为一行。设为保留分行时，每行单独整理，空行、末尾换行均保留，并统一为 LF。

    Args:
        文本 (str): 需要处理的原始字符串。
        保留分行 (bool): 是否逐行整理并保留分行；关闭后把各行整理成一行。

    Returns:
        str: 移除首尾空白、压缩连续空白后的字符串。

    Raises:
        TypeError: 文本必须是字符串；保留分行应为布尔值。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    if not isinstance(保留分行, bool):
        raise TypeError("保留分行应为布尔值")
    if 保留分行:
        return "\n".join(" ".join(行.split()) for 行 in _行边界.split(文本))
    return " ".join(文本.split())


if __name__ == "__main__":
    # 示例1：合并多余空格
    print(整理空白("  A   B\tC  "))

    # 示例2：多行内容合成一行
    print(整理空白(" 甲 \r\n 乙 "))

    # 示例3：逐行保留段落结构
    print(repr(整理空白("\t甲  乙\r\n\r\n", 保留分行=True)))

    # 示例4：空白字符串变为空串
    print(repr(整理空白(" \t　 ")))

    # 示例5：保留分行只接受布尔值
    try:
        整理空白("A B", 保留分行="是")
    except TypeError as 错误:
        print(错误)

    # 示例6：整理订单品名后按名称统计
    品名次数 = {}
    for 名称 in [" 苹果   礼盒 ", "苹果\t礼盒", "红茶"]:
        品名 = 整理空白(名称)
        品名次数[品名] = 品名次数.get(品名, 0) + 1
    print(品名次数)
