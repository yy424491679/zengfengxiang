def 统计文本(内容: str) -> dict[str, int]:
    """一次统计字符串的字符数、非空白字符数、行数、非空行数和 UTF-8 字节数。

    功能说明:
        字符按 Python Unicode 码点计算，多码点组成的一个表情可能占多个字符。
        按 splitlines 分行，末尾单个换行符不额外产生一行。非空行须至少包含一个非空白字符。
        内容为空时各项为 0；含孤立代理码点的字符串不能编码为 UTF-8，会抛出 UnicodeEncodeError。

    Args:
        内容 (str): 要统计或拆分的原始文本。

    Returns:
        dict[str, int]: 含字符数、非空白字符数、行数、非空行数及 UTF-8 字节数的字典。

    Raises:
        TypeError: 内容须为字符串。
    """
    if not isinstance(内容, str):
        raise TypeError("内容须为字符串")
    各行 = 内容.splitlines()
    return {
        "字符数": len(内容),
        "非空白字符数": sum(not 字符.isspace() for 字符 in 内容),
        "行数": len(各行),
        "非空行数": sum(bool(行.strip()) for 行 in 各行),
        "UTF8字节数": len(内容.encode("utf-8")),
    }


if __name__ == "__main__":
    # 示例1：汉字的字符数与字节数
    print(统计文本("中文"))
    # 示例2：空字符串
    print(统计文本(""))
    # 示例3：空行仍参与总行数统计
    print(统计文本("甲\r\n\r\n乙")["行数"])
    # 示例4：只有空格的行不计为非空行
    print(统计文本("  \n好\n")["非空行数"])
    # 示例5：输入类型错误
    try:
        统计文本(None)
    except TypeError as 错误:
        print(错误)
    # 示例6：为待提交的两份摘要标记是否超出字节预算
    for 名称, 摘要 in [("日报", "收到两封邮件"), ("提要", "OK")]:
        数量 = 统计文本(摘要)
        print(名称, 数量["UTF8字节数"], "超限" if 数量["UTF8字节数"] > 10 else "可提交")
