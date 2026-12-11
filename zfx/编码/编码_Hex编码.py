"""兼容历史模块名，复用 Hex编码 的实现。"""

if __package__:
    from .Hex编码 import Hex编码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("Hex编码.py")))["Hex编码"]


def 编码_Hex编码(字符串):
    """把文本先转成 UTF-8 字节，再把每个字节写成两位十六进制数字，结果连在一起。

    功能说明:
        把文本先转成 UTF-8 字节，再把每个字节写成两位十六进制数字，结果连在一起。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        字符串 (str): 要进行编码的字符串。

    Returns:
        str | None: 编码后的 Hex 码字符串 (str)。失败则返回 None
    """
    return _实现(字符串)


编码_Hex编码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(编码_Hex编码("Hello"))

    print("示例2 · 中文和表情")
    print(编码_Hex编码("中文🙂"))

    print("示例3 · 空文本")
    print(编码_Hex编码(""))

    print("示例4 · 含有换行")
    print(编码_Hex编码("A\nB"))

    print("示例5 · 缺失输入")
    print(编码_Hex编码(None))

    print("示例6 · 应用场景：为多语言备注生成十六进制文本")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "十六进制文本", 编码_Hex编码(原文))
