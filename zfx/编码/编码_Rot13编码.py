"""兼容历史模块名，复用 Rot13编码 的实现。"""

if __package__:
    from .Rot13编码 import Rot13编码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("Rot13编码.py")))["Rot13编码"]


def 编码_Rot13编码(字符串):
    """把英文大小写字母向后轮换十三位，其他字符原样保留。

    功能说明:
        把英文大小写字母向后轮换十三位，其他字符原样保留。再调用一次可以还原。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        字符串 (str): 要进行编码的字符串。

    Returns:
        str | None: 编码后的字符串 (str)。
    """
    return _实现(字符串)


编码_Rot13编码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(编码_Rot13编码("Hello"))

    print("示例2 · 中文和表情")
    print(编码_Rot13编码("中文🙂"))

    print("示例3 · 空文本")
    print(编码_Rot13编码(""))

    print("示例4 · 含有换行")
    print(编码_Rot13编码("A\nB"))

    print("示例5 · 缺失输入")
    print(编码_Rot13编码(None))

    print("示例6 · 应用场景：还原英文谜题中的提示词")
    谜题提示 = ["urneg", "oyhr", "中 abba"]
    for 序号, 提示 in enumerate(谜题提示, start=1):
        print("线索", 序号, 编码_Rot13编码(提示))
