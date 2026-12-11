import re


# 与 str.splitlines 识别的换行边界一致；先匹配 CRLF，避免生成两个换行。
_换行模式 = re.compile(r"\r\n|[\n\r\v\f\x1c-\x1e\x85\u2028\u2029]")


def 统一换行(文本: str, 换行符: str = "\n") -> str:
    """把文本中的各种换行统一成指定形式，保留原来的行数、空行和末尾换行。

    功能说明:
        可传 LF（"\\n"）、CRLF（"\\r\\n"）或 CR（"\\r"）。识别范围与 str.splitlines 一致，也能识别 Unicode 行分隔符。

    Args:
        文本 (str): 需要处理的原始字符串。
        换行符 (str): 输出采用的换行形式，可选 LF、CRLF 或 CR。

    Returns:
        str: 采用同一种换行方式的文本。

    Raises:
        TypeError: 文本必须是字符串；换行符必须是字符串。
        ValueError: 换行符应为 LF、CRLF 或 CR。
    """
    if not isinstance(文本, str):
        raise TypeError("文本必须是字符串")
    if not isinstance(换行符, str):
        raise TypeError("换行符必须是字符串")
    if 换行符 not in ("\n", "\r\n", "\r"):
        raise ValueError("换行符应为 LF、CRLF 或 CR")
    return _换行模式.sub(lambda 匹配: 换行符, 文本)


if __name__ == "__main__":
    # 示例1：统一 Windows 和 Linux 换行
    print(repr(统一换行("甲\r\n乙\n丙")))

    # 示例2：转成 Windows 格式
    print(repr(统一换行("甲\n乙", "\r\n")))

    # 示例3：旧式 CR 和 Unicode 行分隔符
    print(repr(统一换行("甲\r乙\u2028丙", "\r")))

    # 示例4：保留空行和末尾换行
    print(repr(统一换行("\n\r\n")))

    # 示例5：拒绝非换行分隔符
    try:
        统一换行("甲\n乙", ",")
    except ValueError as 错误:
        print(错误)

    # 示例6：汇总来自不同系统的日志条数
    日志片段 = ["OK\r\nWARN", "OK\rFAIL\n"]
    各行 = [行 for 片段 in 日志片段 for 行 in 统一换行(片段).splitlines()]
    print(len(各行), 各行.count("OK"))
