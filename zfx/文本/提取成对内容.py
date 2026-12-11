import re


def 提取成对内容(文本: str, 开始标记: str = "(", 结束标记: str = ")", *,
           包含内层: bool = False, 保留标记: bool = False) -> list[str]:
    """按嵌套层次配对括号或自定义标记，返回每对标记之间的原文。

    功能说明:
        默认只返回最外层；包含内层=True 时按开始标记在原文中的顺序输出，外层先于内层。
        保留标记=True 时包含两端。相邻标记得到空串，没有标记返回 []。
        两种标记必须是不同的非空字符串；同一位置有多种匹配时选较长标记。
        多余的结束标记或缺失的结束标记会引发 ValueError 并指出原文下标。
        按字面识别所有标记，包括引号内的标记，不解析编程语言的转义或注释。

    Args:
        文本 (str): 需要处理的原始字符串。
        开始标记 (str): 一段内容左边的边界文字。
        结束标记 (str): 一段内容右边的边界文字。
        包含内层 (bool): 是否同时返回嵌套在较外层标记中的内容。
        保留标记 (bool): 是否在每段结果里保留两侧标记。

    Returns:
        list[str]: 按起始标记顺序提取的内容；无标记时为空列表。

    Raises:
        TypeError: 文本和两个标记必须是字符串；包含内层、保留标记应为布尔值。
        ValueError: 起止标记须为两个不同的非空字符串。
    """
    if not all(isinstance(值, str) for 值 in (文本, 开始标记, 结束标记)):
        raise TypeError("文本和两个标记必须是字符串")
    if not 开始标记 or not 结束标记 or 开始标记 == 结束标记:
        raise ValueError("起止标记须为两个不同的非空字符串")
    if type(包含内层) is not bool or type(保留标记) is not bool:
        raise TypeError("包含内层、保留标记应为布尔值")
    候选标记 = sorted((开始标记, 结束标记), key=len, reverse=True)
    模式 = re.compile("|".join(re.escape(标记) for 标记 in 候选标记))
    栈 = []
    结果 = []
    for 命中 in 模式.finditer(文本):
        下标 = 命中.start()
        if 命中.group() == 开始标记:
            结果位置 = None
            if 包含内层 or not 栈:
                结果位置 = len(结果)
                结果.append("")
            栈.append((下标, 结果位置))
        else:
            if not 栈:
                raise ValueError(f"下标 {下标} 的结束标记没有对应的开始标记")
            开头, 结果位置 = 栈.pop()
            if 结果位置 is not None:
                结果[结果位置] = 文本[开头:命中.end()] if 保留标记 else 文本[开头 + len(开始标记):下标]
    if 栈:
        raise ValueError(f"下标 {栈[-1][0]} 的开始标记没有对应的结束标记")
    return 结果


if __name__ == "__main__":


    # 示例1：默认只取最外层
    print(提取成对内容("(上海(浦东))(北京)"))

    # 示例2：同时输出内层
    print(提取成对内容("(上海(浦东))(北京)", 包含内层=True))

    # 示例3：保留花括号
    print(提取成对内容("模板{姓名}", "{", "}", 保留标记=True))

    # 示例4：空内容与空文本
    print(提取成对内容("()"), 提取成对内容(""))

    # 示例5：找到配对错误的下标
    try:
        提取成对内容("数量(3")
    except ValueError as 错误:
        print(错误)

    # 示例6：从组合订单中保留外层包裹及其内部结构
    订单 = "发运【茶礼【绿茶】【红茶】】和【咖啡】"
    包裹 = 提取成对内容(订单, "【", "】")
    for 序号, 品名 in enumerate(包裹, start=1):
        print("包裹", 序号, 品名)
