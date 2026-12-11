def 解析键值行(文本: str, 分隔符: str = "=", *, 重复键: str = "报错",
          去除首尾空白: bool = True, 注释前缀: str | None = "#") -> dict[str, str]:
    """将每行的“键=值”读取为字符串字典。

    功能说明:
        只按第一个分隔符分开，因此值可以包含分隔符，也可以为空。
        忽略空白行和整行注释（默认首个非空白字符为 #），行内的 # 保留；传 注释前缀=None 可禁用注释。
        默认清理键和值的两端空白。键区分大小写；缺少分隔符、键为空以及默认遇到重复键时抛出含行号的 ValueError。
        重复键支持“报错”“保留首个”“保留末个”。末个覆盖同键的值，字典顺序由首次出现的位置决定。
        各行独立解析，空文本或只有注释时返回空字典。

    Args:
        文本 (str): 需要处理的原始字符串。
        分隔符 (str): 区分每行键和值的文字；只按第一次出现的位置切开。
        重复键 (str): 同名键的处理方式，可用“报错”“保留首个”“保留末个”。
        去除首尾空白 (bool): 是否删除键和值两侧的空白。
        注释前缀 (str | None): 整行注释的起始记号，None 表示不处理注释行。

    Returns:
        dict[str, str]: 键和值均为字符串的字典；无有效数据行时为空字典。

    Raises:
        TypeError: 文本和分隔符必须是字符串；去除首尾空白必须是布尔值。
        ValueError: 分隔符不能为空，重复键须为报错、保留首个或保留末个；注释前缀必须为非空字符串或 None。
    """
    if not isinstance(文本, str) or not isinstance(分隔符, str):
        raise TypeError("文本和分隔符必须是字符串")
    if not 分隔符 or 重复键 not in ("报错", "保留首个", "保留末个"):
        raise ValueError("分隔符不能为空，重复键须为报错、保留首个或保留末个")
    if 注释前缀 is not None and (not isinstance(注释前缀, str) or not 注释前缀):
        raise ValueError("注释前缀必须为非空字符串或 None")
    if type(去除首尾空白) is not bool:
        raise TypeError("去除首尾空白必须是布尔值")
    结果 = {}
    for 行号, 行 in enumerate(文本.splitlines(), 1):
        if not 行.strip() or (注释前缀 is not None and 行.lstrip().startswith(注释前缀)):
            continue
        键, 已找到, 值 = 行.partition(分隔符)
        if not 已找到:
            raise ValueError(f"第 {行号} 行缺少分隔符")
        if 去除首尾空白:
            键, 值 = 键.strip(), 值.strip()
        if not 键.strip():
            raise ValueError(f"第 {行号} 行的键为空")
        if 键 in 结果:
            if 重复键 == "报错":
                raise ValueError(f"第 {行号} 行的键重复：{键}")
            if 重复键 == "保留首个":
                continue
        结果[键] = 值
    return 结果


if __name__ == "__main__":
    # 示例1：读取配置
    print(解析键值行("类别 = 图书\n数量=5"))

    # 示例2：值中含等号
    print(解析键值行("表达式=A=B"))

    # 示例3：跳过注释和空行
    print(解析键值行("# 税率\n\n税率 = 0.03\n"))

    # 示例4：只保留最后的修改
    print(解析键值行("数量=1\n数量=2", 重复键="保留末个"))

    # 示例5：报告发生错误的行号
    try:
        解析键值行("数量=2\n缺少分隔符")
    except ValueError as 错误:
        print(错误)

    # 示例6：从交接记录中读出需要汇报的字段
    交接 = "# 夜班交接\n班次：夜班\n完成：7\n备注：要点：检查待办"
    字段 = 解析键值行(交接, "：")
    print(f"{字段['班次']}完成 {字段['完成']} 项；{字段['备注']}")
