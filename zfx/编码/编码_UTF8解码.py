"""兼容历史模块名，复用 UTF8解码 的实现。"""

if __package__:
    from .UTF8解码 import UTF8解码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("UTF8解码.py")))["UTF8解码"]


def 编码_UTF8解码(字节串):
    """把 UTF-8 字节串还原成文本。

    功能说明:
        把 UTF-8 字节串还原成文本。遇到无效字节时返回 False。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        字节串 (bytes): 要解码的 UTF-8 编码的字节序列。

    Returns:
        str | Literal[False]: 如果成功解码，则返回表示解码后的 Unicode 字符串，否则返回 False。
    """
    return _实现(字节串)


编码_UTF8解码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 英文数据")
    print(编码_UTF8解码(b"Hi"))

    print("示例2 · 中文数据")
    print(编码_UTF8解码("中文".encode("utf-8")))

    print("示例3 · 空字节串")
    print(编码_UTF8解码(b""))

    print("示例4 · 换行符")
    print(编码_UTF8解码(b"A\nB"))

    print("示例5 · 损坏的字节")
    print(编码_UTF8解码(b"\xff"))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = [b"OK", "已完成".encode("utf-8"), b"\xff"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = 编码_UTF8解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
