"""兼容历史模块名，复用 URL解码 的实现。"""

if __package__:
    from .URL解码 import URL解码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("URL解码.py")))["URL解码"]


def 编码_URL解码(字符串):
    """还原 URL 中的百分号编码，字面加号保持原样。

    功能说明:
        还原 URL 中的百分号编码，字面加号保持原样。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        字符串 (str): 要进行解码的字符串。

    Returns:
        str | None: 解码后的字符串 (str)。发生异常则返回None
    """
    return _实现(字符串)


编码_URL解码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 中文编码")
    print(编码_URL解码("%E4%B8%AD"))

    print("示例2 · 编码后的空格")
    print(编码_URL解码("A%20B"))

    print("示例3 · 空文本")
    print(编码_URL解码(""))

    print("示例4 · 加号字符")
    print(编码_URL解码("A+B"))

    print("示例5 · 缺失输入")
    print(编码_URL解码(None))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = ["%E8%8C%B6", "A%20B"]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = 编码_URL解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
