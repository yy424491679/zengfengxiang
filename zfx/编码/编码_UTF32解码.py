"""兼容历史模块名，复用 UTF32解码 的实现。"""

if __package__:
    from .UTF32解码 import UTF32解码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("UTF32解码.py")))["UTF32解码"]


def 编码_UTF32解码(utf32_bytes):
    """按 UTF-32 读取字节串并还原文字。

    功能说明:
        按 UTF-32 读取字节串并还原文字。无法解码时返回 None。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        utf32_bytes (bytes): UTF-32 编码的字节序列。

    Returns:
        str | None: 解码后的字符串 (str)。失败则返回 None
    """
    return _实现(utf32_bytes)


编码_UTF32解码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 英文数据")
    print(编码_UTF32解码("Hi".encode("utf-32")))

    print("示例2 · 中文数据")
    print(编码_UTF32解码("中文".encode("utf-32")))

    print("示例3 · 带字节序标记的空文本")
    print(编码_UTF32解码("".encode("utf-32")))

    print("示例4 · 表情数据")
    print(编码_UTF32解码("🙂".encode("utf-32")))

    print("示例5 · 截断的字节")
    print(编码_UTF32解码(b"\xff"))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = ["状态".encode("utf-32"), "完成".encode("utf-32"), b"\xff"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = 编码_UTF32解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
