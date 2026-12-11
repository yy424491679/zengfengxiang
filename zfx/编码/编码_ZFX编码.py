"""兼容历史模块名，复用 ZFX编码 的实现。"""

if __package__:
    from .ZFX编码 import ZFX编码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("ZFX编码.py")))["ZFX编码"]


def 编码_ZFX编码(字符串):
    """将文字的 UTF-32 字节按每个字符一组写成十六进制文本，各组之间用空格分开。

    功能说明:
        将文字的 UTF-32 字节按每个字符一组写成十六进制文本，各组之间用空格分开。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        字符串 (str): 要编码的 Unicode 字符串。

    Returns:
        str | None: ZFX编码的字符串 (str)。失败则返回 None
    """
    return _实现(字符串)


编码_ZFX编码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(编码_ZFX编码("Hello"))

    print("示例2 · 中文和表情")
    print(编码_ZFX编码("中文🙂"))

    print("示例3 · 空文本")
    print(编码_ZFX编码(""))

    print("示例4 · 含有换行")
    print(编码_ZFX编码("A\nB"))

    print("示例5 · 缺失输入")
    print(编码_ZFX编码(None))

    print("示例6 · 应用场景：为多语言备注生成 ZFX 文本")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "ZFX 文本", 编码_ZFX编码(原文))
