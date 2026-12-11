"""兼容历史模块名，复用 十六进制文本到字符串 的实现。"""

if __package__:
    from .十六进制文本到字符串 import 十六进制文本到字符串 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("十六进制文本到字符串.py")))["十六进制文本到字符串"]


def 编码_十六进制文本到字符串(hex_text):
    """读取两位一组的十六进制字节，按 UTF-8 还原原文；字节之间可以有空格。

    功能说明:
        读取两位一组的十六进制字节，按 UTF-8 还原原文；字节之间可以有空格。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        hex_text (str): 要转换的16进制文本，每个字节用两个字符表示，中间用空格分隔。

    Returns:
        str | None: 转换后的字符串。如果输入无效或出现异常，返回 None。
    """
    return _实现(hex_text)


编码_十六进制文本到字符串.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 空格分隔的字节")
    print(编码_十六进制文本到字符串("48 69"))

    print("示例2 · 中文字节")
    print(编码_十六进制文本到字符串("e4 b8 ad"))

    print("示例3 · 空文本")
    print(编码_十六进制文本到字符串(""))

    print("示例4 · 连续十六进制数字")
    print(编码_十六进制文本到字符串("4869"))

    print("示例5 · 非法字符")
    print(编码_十六进制文本到字符串("GG"))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = ["48 69", "e4 b8 ad", "ZZ"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = 编码_十六进制文本到字符串(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
