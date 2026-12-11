"""兼容历史模块名，复用 Hex解码 的实现。"""

if __package__:
    from .Hex解码 import Hex解码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("Hex解码.py")))["Hex解码"]


def 编码_Hex解码(字符串):
    """把十六进制数字还原成字节，再按 UTF-8 读成文字。

    功能说明:
        把十六进制数字还原成字节，再按 UTF-8 读成文字。无效输入返回 None。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        字符串 (str): 要进行解码的 Hex 码字符串。

    Returns:
        str | None: 解码后的字符串 (str)。失败则返回 None
    """
    return _实现(字符串)


编码_Hex解码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(编码_Hex解码("4869"))

    print("示例2 · 中文字节")
    print(编码_Hex解码("e4b8ad"))

    print("示例3 · 空文本")
    print(编码_Hex解码(""))

    print("示例4 · 空格分隔")
    print(编码_Hex解码("48 69"))

    print("示例5 · 非法十六进制字符")
    print(编码_Hex解码("GG"))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = ["4869", "e4b8ad", "ZZ"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = 编码_Hex解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
