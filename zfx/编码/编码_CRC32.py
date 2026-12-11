"""兼容历史模块名，复用 CRC32 的实现。"""

if __package__:
    from .CRC32 import CRC32 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("CRC32.py")))["CRC32"]


def 编码_CRC32(字符串):
    """计算输入文本的 UTF-8 字节所对应的 CRC32 整数校验值，可用于快速核对数据。

    功能说明:
        计算输入文本的 UTF-8 字节所对应的 CRC32 整数校验值，可用于快速核对数据。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        字符串 (str): 要计算校验和的字符串。

    Returns:
        int | None: CRC32 校验和 (int)。
    """
    return _实现(字符串)


编码_CRC32.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(编码_CRC32("Hello"))

    print("示例2 · 中文和表情")
    print(编码_CRC32("中文🙂"))

    print("示例3 · 空文本")
    print(编码_CRC32(""))

    print("示例4 · 含有换行")
    print(编码_CRC32("A\nB"))

    print("示例5 · 缺失输入")
    print(编码_CRC32(None))

    print("示例6 · 应用场景：生成配置项内容校验清单")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "校验值", 编码_CRC32(原文))
