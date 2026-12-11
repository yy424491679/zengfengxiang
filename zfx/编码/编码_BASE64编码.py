"""兼容历史模块名，复用 BASE64编码 的实现。"""

if __package__:
    from .BASE64编码 import BASE64编码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("BASE64编码.py")))["BASE64编码"]


def 编码_BASE64编码(数据):
    """把文本或字节串转换成可复制的 Base64 文本。

    功能说明:
        把文本或字节串转换成可复制的 Base64 文本。字符串会先按 UTF-8 编码。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        数据 (str | bytes): 待编码的数据，可以是字符串或字节串。

    Returns:
        str | Literal[False]: 编码后的 BASE64 字符串，如果编码失败或者出现异常则返回False。
    """
    return _实现(数据)


编码_BASE64编码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(编码_BASE64编码("Hello"))

    print("示例2 · 中文和表情")
    print(编码_BASE64编码("中文🙂"))

    print("示例3 · 空文本")
    print(编码_BASE64编码(""))

    print("示例4 · 含有换行")
    print(编码_BASE64编码("A\nB"))

    print("示例5 · 缺失输入")
    print(编码_BASE64编码(None))

    print("示例6 · 应用场景：把多语言备注转换为 Base64 文本")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "Base64 文本", 编码_BASE64编码(原文))
