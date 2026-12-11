"""兼容历史模块名，复用 UTF32编码 的实现。"""

if __package__:
    from .UTF32编码 import UTF32编码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("UTF32编码.py")))["UTF32编码"]


def 编码_UTF32编码(字符串):
    """将文字转换为带字节序标记的 UTF-32 字节串。

    功能说明:
        将文字转换为带字节序标记的 UTF-32 字节串。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        字符串 (str): 要编码的 Unicode 字符串。

    Returns:
        bytes | None: UTF-32 编码的字节序列 (bytes)。失败则返回 None
    """
    return _实现(字符串)


编码_UTF32编码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(编码_UTF32编码("Hello"))

    print("示例2 · 中文和表情")
    print(编码_UTF32编码("中文🙂"))

    print("示例3 · 空文本")
    print(编码_UTF32编码(""))

    print("示例4 · 含有换行")
    print(编码_UTF32编码("A\nB"))

    print("示例5 · 缺失输入")
    print(编码_UTF32编码(None))

    print("示例6 · 应用场景：查看不同字符的 UTF-32 数据")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "UTF-32 字节串", 编码_UTF32编码(原文))
