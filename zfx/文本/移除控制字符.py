from unicodedata import category


def 移除控制字符(文本: str, *, 保留换行: bool = True, 保留制表: bool = True) -> str:
    """删除 Unicode 的 Cc 类控制字符，如空字符、响铃和 DEL。

    功能说明:
        默认保留 CR、LF 以及水平制表符 TAB，可分别关闭。
        只处理 Cc 类，保留表情中的零宽连接符（ZWJ）、变体选择符等格式字符，Unicode 行分隔符 U+2028 等也不在 Cc 类。

    Args:
        文本 (str): 需要处理的原始字符串。
        保留换行 (bool): 是否保留原有的换行符。
        保留制表 (bool): 是否保留水平制表符。

    Returns:
        str: 删除选定控制字符后的文本。

    Raises:
        TypeError: 文本必须是字符串；保留换行和保留制表应为布尔值。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    if not isinstance(保留换行, bool) or not isinstance(保留制表, bool):
        raise TypeError("保留换行和保留制表应为布尔值")
    保留 = ("\r\n" if 保留换行 else "") + ("\t" if 保留制表 else "")
    return "".join(字符 for 字符 in 文本 if 字符 in 保留 or category(字符) != "Cc")


if __name__ == "__main__":
    # 示例1：清除响铃和空字符
    print(移除控制字符("A\x07B\x00C"))

    # 示例2：默认保留换行和制表符
    print(repr(移除控制字符("件数\t2\r\n")))

    # 示例3：需要单行时去掉 CR、LF 和制表符
    print(移除控制字符(" A\r\nB\t ", 保留换行=False, 保留制表=False))

    # 示例4：保留组合表情
    print(移除控制字符("👩\u200d💻\x7f") == "👩\u200d💻")

    # 示例5：拒绝错误的选项类型
    try:
        移除控制字符("A", 保留制表=1)
    except TypeError as 错误:
        print(错误)

    # 示例6：把设备导出的编号清理后与库存记录匹配
    库存 = {"A-10": "可用", "B-20": "已分配"}
    for 原始编号 in ["A-\x0010", "B-20\x07"]:
        编号 = 移除控制字符(原始编号)
        print(编号, 库存.get(编号, "无记录"))
