from difflib import unified_diff


def 比较文本行(原文: str, 新文: str, *, 上下文行数: int = 2,
          原文名: str = "原文", 新文名: str = "新文") -> str:
    """逐行比较两个字符串，生成带前后文的差异报告。

    功能说明:
        删除行前有减号，新增行前有加号。

        两份文本按 splitlines 规则分行，换行形式和末行有无结束符不计为差异。
        行内容相同则返回空串。上下文行数为非负整数，0 表示只显示变动。

    Args:
        原文 (str): 比较前的文本。
        新文 (str): 需要与原文比较的文本。
        上下文行数 (int): 差异附近额外显示多少行相同的内容。
        原文名 (str): 差异报告中显示的旧版本名称。
        新文名 (str): 差异报告中显示的新版本名称。

    Returns:
        str: 带上下文的差异报告；两者无行内容差异时为空字符串。

    Raises:
        TypeError: 两份文本及名称均须为字符串。
        ValueError: 上下文行数须为非负整数。
    """
    if not all(isinstance(值, str) for 值 in (原文, 新文, 原文名, 新文名)):
        raise TypeError("两份文本及名称均须为字符串")
    if type(上下文行数) is not int or 上下文行数 < 0:
        raise ValueError("上下文行数须为非负整数")
    行 = unified_diff(原文.splitlines(), 新文.splitlines(), fromfile=原文名,
                     tofile=新文名, n=上下文行数, lineterm="")
    return "\n".join(行)


if __name__ == "__main__":
    # 示例1：一项内容被替换
    print(比较文本行("价格 8", "价格 9"))
    # 示例2：两份文本相同
    print(repr(比较文本行("相同", "相同")))
    # 示例3：从空文本开始添加
    print(比较文本行("", "新增"))
    # 示例4：仅换行形式不同
    print(repr(比较文本行("甲\r\n乙", "甲\n乙\n")))
    # 示例5：上下文行数不能为负数
    try:
        比较文本行("甲", "乙", 上下文行数=-1)
    except ValueError as 错误:
        print(错误)
    # 示例6：核对配置修改，给两份文本标上版本
    旧配置 = "站点=书店\n重试=1\n语言=中文"
    新配置 = "站点=书店\n重试=3\n语言=中文"
    print(比较文本行(旧配置, 新配置, 原文名="上线前", 新文名="待上线", 上下文行数=1))
