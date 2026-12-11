import csv
from io import StringIO


def 解析分隔表格(文本: str, 分隔符: str = ",", *, 引号字符: str = '"',
           跳过空行: bool = False) -> list[list[str]]:
    """按 CSV 规则将整段文本读为二维字符串列表，也可用制表符等其他单字符分隔符。

    功能说明:
        首行（如果有标题）照原样返回；不会猜类型或补齐列数。支持引号内的分隔符、换行及两枚连续引号表示的一枚引号。
        空文本返回 []，独立空行返回 [] 这一行；结尾的单个换行符不额外造行。空字段返回空字符串，
        跳过空行=True 只略去没有字段的行，引号中的空字段保留。格式错误会抛出含物理行号的 ValueError。
        分隔符和引号字符须是两个不同的单字符，都不能是回车或换行。

    Args:
        文本 (str): 需要处理的原始字符串。
        分隔符 (str): 相邻单元格之间的单个字符，例如逗号或制表符。
        引号字符 (str): 包围字段的单个字符，不能与分隔符相同。
        跳过空行 (bool): 是否略过空行。

    Returns:
        list[list[str]]: 按行分组的字符串单元格；空文本返回空列表。

    Raises:
        TypeError: 文本必须是字符串；跳过空行必须是布尔值。
        ValueError: 分隔符不能与引号字符相同。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    if type(跳过空行) is not bool:
        raise TypeError("跳过空行必须是布尔值")
    for 名称, 字符 in (("分隔符", 分隔符), ("引号字符", 引号字符)):
        if not isinstance(字符, str) or len(字符) != 1 or 字符 in "\r\n":
            raise ValueError(f"{名称}须为单个非换行字符")
    if 分隔符 == 引号字符:
        raise ValueError("分隔符不能与引号字符相同")
    with StringIO(文本, newline="") as 输入:
        读取器 = csv.reader(输入, delimiter=分隔符, quotechar=引号字符, strict=True)
        try:
            return [行 for 行 in 读取器 if 行 or not 跳过空行]
        except csv.Error as 错误:
            raise ValueError(f"表格在物理行 {读取器.line_num} 附近解析失败：{错误}") from 错误


if __name__ == "__main__":
    # 示例1：阅读逗号分隔的清单
    print(解析分隔表格("班次,数量\n早班,10"))

    # 示例2：读取制表符
    print(解析分隔表格("甲\t乙\t丙", "\t"))

    # 示例3：引号保护内部逗号
    print(解析分隔表格('甲,"一、二,三"'))

    # 示例4：引号中的空字段不属于空行
    print(解析分隔表格('\n""\n', 跳过空行=True))

    # 示例5：找出不完整的引号
    try:
        解析分隔表格('甲,"未闭合')
    except ValueError as 错误:
        print(错误)

    # 示例6：统计工单，保留跨行备注和引号
    原文 = '班次,数量,备注\r\n白班,7,"甲说""完成""\r\n已核对"\r\n夜班,3,正常'
    标题, *数据 = 解析分隔表格(原文)
    print(标题, "总数量", sum(int(行[1]) for 行 in 数据))
    print("首份备注", 数据[0][2])
