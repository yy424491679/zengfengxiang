import re


def 正则查找(文本: str, 表达式: str, *, 分组: int | str = 0, 忽略大小写: bool = False,
         多行: bool = False, 跨行: bool = False) -> list[str | None]:
    """用正则表达式按原文顺序找出匹配内容，始终返回列表。

    功能说明:
        即使只有一次命中也不会变成字符串。

        分组=0 返回整段匹配；传正的组号或命名组名称可只取指定部分。可选组未参与返回 None，
        参与但匹配了零个字符时返回空串；没有匹配返回 []。空表达式可匹配字符间的空位置。
        多行=True 让 ^ 和 $ 匹配每行的开头和结尾，跨行=True 让点号也能匹配换行。
        表达式错误抛出 re.error，分组不存在抛出 IndexError，即使原文没有匹配也会校验分组。

    Args:
        文本 (str): 需要处理的原始字符串。
        表达式 (str): Python 正则表达式，用于指定匹配规则。
        分组 (int | str): 返回哪个捕获组；0 取完整匹配，也可指定组号或组名。
        忽略大小写 (bool): 是否在匹配时忽略字母大小写。
        多行 (bool): 是否让 ^ 和 $ 匹配每一行的开头和结尾。
        跨行 (bool): 是否让正则表达式中的点号也匹配换行符。

    Returns:
        list[str | None]: 依次匹配到的文本；可选组未参与时对应元素是 None。

    Raises:
        TypeError: 文本和表达式必须是字符串；忽略大小写、多行、跨行应为布尔值；分组应为整数或命名组名称。
    """
    if not isinstance(文本, str) or not isinstance(表达式, str):
        raise TypeError("文本和表达式必须是字符串")
    if not all(type(值) is bool for 值 in (忽略大小写, 多行, 跨行)):
        raise TypeError("忽略大小写、多行、跨行应为布尔值")
    标志 = (re.IGNORECASE if 忽略大小写 else 0) | (re.MULTILINE if 多行 else 0) | (re.DOTALL if 跨行 else 0)
    模式 = re.compile(表达式, 标志)
    if isinstance(分组, str):
        if 分组 not in 模式.groupindex:
            raise IndexError(f"正则中没有名为 {分组!r} 的分组")
    elif type(分组) is int:
        if not 0 <= 分组 <= 模式.groups:
            raise IndexError(f"分组编号 {分组} 不存在")
    else:
        raise TypeError("分组应为整数或命名组名称")
    return [匹配.group(分组) for 匹配 in 模式.finditer(文本)]


if __name__ == "__main__":


    # 示例1：整段匹配
    print(正则查找("订单A07，B12", r"[A-Z]\d+"))

    # 示例2：按组号获取数字
    print(正则查找("A07 B12", r"[A-Z](\d+)", 分组=1))

    # 示例3：没有参与的可选组
    print(正则查找("A A7", r"A(\d+)?", 分组=1))

    # 示例4：按行查找
    print(正则查找("ok\nERR 7", r"^ERR.*", 多行=True))

    # 示例5：无效表达式
    try:
        正则查找("abc", "(")
    except re.error as 错误:
        print(错误)

    # 示例6：从日志提取订单号，保留前导零
    日志 = "id=A007 已入库；id=B091 已出库"
    订单号 = 正则查找(日志, r"id=(?P<编号>[A-Z]\d+)", 分组="编号")
    print("共", len(订单号), "单", 订单号)
