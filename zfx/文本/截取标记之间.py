import re


def 截取标记之间(文本: str, 开始标记: str, 结束标记: str, *,
           起始位置: int = 0, 忽略大小写: bool = False) -> str | None:
    """找到指定位置之后的第一对标记，返回中间的原文。

    功能说明:
        缺少任一标记时返回 None。

        两个标记都须为非空字符串，可以相同。相邻标记的内容是空串。按最近的结束标记截取，
        内容可跨行。遇到嵌套括号时若需要按层次配对，请用 提取成对内容。

    Args:
        文本 (str): 需要处理的原始字符串。
        开始标记 (str): 一段内容左边的边界文字。
        结束标记 (str): 一段内容右边的边界文字。
        起始位置 (int): 从原文的哪个下标寻找开始标记；首字符下标为 0。
        忽略大小写 (bool): 是否在匹配时忽略字母大小写。

    Returns:
        str | None: 首对完整标记之间的文字；缺少标记时返回 None，相邻标记返回空字符串。

    Raises:
        TypeError: 文本、开始标记和结束标记必须是字符串；忽略大小写应为布尔值；起始位置应为整数。
        ValueError: 开始标记和结束标记都不能为空串。
    """
    if not all(isinstance(值, str) for 值 in (文本, 开始标记, 结束标记)):
        raise TypeError("文本、开始标记和结束标记必须是字符串")
    if not 开始标记 or not 结束标记:
        raise ValueError("开始标记和结束标记都不能为空串")
    if type(忽略大小写) is not bool:
        raise TypeError("忽略大小写应为布尔值")
    标志 = re.IGNORECASE if 忽略大小写 else 0
    开始模式 = re.compile(re.escape(开始标记), 标志)
    结束模式 = re.compile(re.escape(结束标记), 标志)
    if type(起始位置) is not int:
        raise TypeError("起始位置应为整数")
    if 起始位置 < 0:
        起始位置 = max(0, len(文本) + 起始位置)
    if 起始位置 >= len(文本):
        return None
    开头 = 开始模式.search(文本, 起始位置)
    if 开头 is None:
        return None
    结尾 = 结束模式.search(文本, 开头.end())
    return None if 结尾 is None else 文本[开头.end():结尾.start()]


if __name__ == "__main__":


    # 示例1：取第一个括号内的内容
    print(截取标记之间("订单[甲]状态[新]", "[", "]"))

    # 示例2：同一个符号作为两侧标记
    print(截取标记之间('书名是"春日"', '"', '"'))

    # 示例3：相邻标记与缺失标记
    print(repr(截取标记之间("[]", "[", "]")), 截取标记之间("[?", "[", "]"))

    # 示例4：指定起始位置
    print(截取标记之间("【甲】【乙】", "【", "】", 起始位置=3))

    # 示例5：拒绝空结束标记
    try:
        截取标记之间("数据", "<", "")
    except ValueError as 错误:
        print(错误)

    # 示例6：取日志中的业务编号并区分未填写
    for 行 in ["ID[A07] 已付款", "ID[] 待处理", "待补录"]:
        编号 = 截取标记之间(行, "ID[", "]")
        print("找不到编号字段" if 编号 is None else 编号 or "编号为空")
