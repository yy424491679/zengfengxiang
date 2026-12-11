"""兼容历史模块名，复用 ZFX解码 的实现。"""

if __package__:
    from .ZFX解码 import ZFX解码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("ZFX解码.py")))["ZFX解码"]


def 编码_ZFX解码(ZFX编码字符串):
    """读取 ZFX 格式中按小端顺序写出的 UTF-32 十六进制字节，还原为原文。

    功能说明:
        读取 ZFX 格式中按小端顺序写出的 UTF-32 十六进制字节，还原为原文。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        ZFX编码字符串 (str): ZFX编码的字符串。

    Returns:
        str | None: 解码后的原始字符串 (str)。失败则返回 None
    """
    return _实现(ZFX编码字符串)


编码_ZFX解码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 英文字母")
    print(编码_ZFX解码("41000000"))

    print("示例2 · 中文字符")
    print(编码_ZFX解码("2D4E0000"))

    print("示例3 · 空文本")
    print(编码_ZFX解码(""))

    print("示例4 · 多个字符")
    print(编码_ZFX解码("41000000 42000000"))

    print("示例5 · 损坏的编码")
    print(编码_ZFX解码("GG"))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = ["41000000 42000000", "2D4E0000", "GG"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = 编码_ZFX解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
