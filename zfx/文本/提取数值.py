import re


def 提取数值(文本: str) -> list[str]:
    """按出现顺序提取原文中的十进制数字片段，保留正负号、小数位、前导零和科学计数法写法。

    功能说明:
        使用 ASCII 数字。返回字符串列表，方便调用者自行选择 int、float 或 Decimal。
        没有匹配时返回 []。此函数匹配数字片段，逗号是分隔符，日期或编号中的数字也会匹配。

    Args:
        文本 (str): 需要处理的原始字符串。

    Returns:
        list[str]: 按出现顺序提取的数字字符串；无匹配时为空列表。

    Raises:
        TypeError: 文本须为字符串。
    """
    if not isinstance(文本, str):
        raise TypeError("文本须为字符串")
    return re.findall(r"[+-]?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?", 文本)


if __name__ == "__main__":
    # 示例1：取温度
    print(提取数值("室外 -3.5°C，室内 +18°C"))
    # 示例2：保留小数位和科学计数法
    print(提取数值("数量 .50；测量值 1.2e-3"))
    # 示例3：保留编号前面的零
    print(提取数值("批次 007"))
    # 示例4：没有数字
    print(提取数值("等待测量"))
    # 示例5：输入不是字符串
    try:
        提取数值(18)
    except TypeError as 错误:
        print(错误)
    # 示例6：精确合计一份简单金额记录
    from decimal import Decimal
    金额 = [Decimal(值) for 值 in 提取数值("收入 18.60；退款 -3.20；收入 4.50")]
    print("净额", sum(金额, Decimal(0)))
