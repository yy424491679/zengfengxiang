from typing import SupportsIndex


def 截取文本(文本: str, 开始: SupportsIndex | None = None, 结束: SupportsIndex | None = None,
         步长: SupportsIndex | None = None) -> str:
    """按 Python 切片规则取出字符串的一段。

    功能说明:
        索引从 0 起，包含开始位置，不包含结束位置。
        省略范围时按切片规则取到相应边界。负数从末尾计算，负步长可反向读取；越界会自动截到边界，步长不能为 0。
        位置按 Unicode 码点计算，普通汉字各占一个位置，组合表情可能包含多个位置。

    Args:
        文本 (str): 需要处理的原始字符串。
        开始 (SupportsIndex | None): 切片的起始下标，包含这个位置；None 使用切片默认边界。
        结束 (SupportsIndex | None): 切片的停止下标，不包含这个位置；None 使用切片默认边界。
        步长 (SupportsIndex | None): 取字符的间隔；负数从右至左，不能为 0。

    Returns:
        str: 从原始字符串按指定切片取出的字符。

    Raises:
        TypeError: 文本必须是字符串。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    return 文本[开始:结束:步长]


if __name__ == "__main__":
    # 示例1：取前两个汉字
    print(截取文本("春夏秋冬", 0, 2))

    # 示例2：从末尾倒数
    print(截取文本("订单编号A123", -4))

    # 示例3：反向读取
    print(截取文本("春夏秋冬", 步长=-1))

    # 示例4：范围越界及空区间
    print(repr(截取文本("abc", 8, 12)))

    # 示例5：步长为零会抛出异常
    try:
        截取文本("abc", 步长=0)
    except ValueError as 错误:
        print(错误)

    # 示例6：从固定格式的发货编号分别取出批次和流水号
    for 编号 in ["A012347", "B020018"]:
        print("批次", 截取文本(编号, 0, 3), "流水号", 截取文本(编号, 3))
