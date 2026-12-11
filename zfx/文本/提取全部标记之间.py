import re


def 提取全部标记之间(文本: str, 开始标记: str, 结束标记: str, *,
             忽略大小写: bool = False) -> list[str]:
    """从左到右提取所有互不重叠的标记对之间的原文，按出现顺序返回列表。

    功能说明:
        允许起止标记相同。相邻标记会产生空字符串，末尾缺少结束标记的片段会忽略。
        没有完整标记对时返回 []；任一标记是空串会抛出 ValueError。嵌套请用 提取成对内容。

    Args:
        文本 (str): 需要处理的原始字符串。
        开始标记 (str): 一段内容左边的边界文字。
        结束标记 (str): 一段内容右边的边界文字。
        忽略大小写 (bool): 是否在匹配时忽略字母大小写。

    Returns:
        list[str]: 完整标记对之间的原文列表；无完整标记对时为空列表。

    Raises:
        TypeError: 文本、开始标记和结束标记必须是字符串；忽略大小写应为布尔值。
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
    位置 = 0
    结果 = []
    while 开头 := 开始模式.search(文本, 位置):
        结尾 = 结束模式.search(文本, 开头.end())
        if 结尾 is None:
            break
        结果.append(文本[开头.end():结尾.start()])
        位置 = 结尾.end()
    return 结果


if __name__ == "__main__":


    # 示例1：两组括号
    print(提取全部标记之间("[A]：[B]", "[", "]"))

    # 示例2：相邻标记的空内容保留
    print(提取全部标记之间("[]有[]", "[", "]"))

    # 示例3：忽略末尾未闭合片段
    print(提取全部标记之间("[A][未完成", "[", "]"))

    # 示例4：起止标记可以相同
    print(提取全部标记之间('"甲" / "乙"', '"', '"'))

    # 示例5：拒绝空开始标记
    try:
        提取全部标记之间("", "", "]")
    except ValueError as 错误:
        print(错误)

    # 示例6：从通知中收集有效订单号
    通知 = "订单【A-07】、【】和【A-10】已发出"
    订单号 = [编号 for 编号 in 提取全部标记之间(通知, "【", "】") if 编号]
    print("发出", len(订单号), "单", 订单号)
