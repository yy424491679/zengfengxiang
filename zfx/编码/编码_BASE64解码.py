"""兼容历史模块名，复用 BASE64解码 的实现。"""

if __package__:
    from .BASE64解码 import BASE64解码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("BASE64解码.py")))["BASE64解码"]


def 编码_BASE64解码(编码数据):
    """把 Base64 文本还原成 UTF-8 字符串。

    功能说明:
        把 Base64 文本还原成 UTF-8 字符串。填充不完整或结果无法按 UTF-8 解码时返回 False。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        编码数据 (str): 待解码的 BASE64 编码数据。

    Returns:
        str | Literal[False]: 成功时返回 UTF-8 文本；无法解码时返回 False。
    """
    return _实现(编码数据)


编码_BASE64解码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 英文数据")
    print(编码_BASE64解码("SGk="))

    print("示例2 · 中文数据")
    print(编码_BASE64解码("5Lit5paH"))

    print("示例3 · 空文本")
    print(编码_BASE64解码(""))

    print("示例4 · 表情数据")
    print(编码_BASE64解码("8J+Zgg=="))

    print("示例5 · 不完整的填充")
    print(编码_BASE64解码("abc"))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = ["5Lit5paH", "SGk=", "abc"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = 编码_BASE64解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
