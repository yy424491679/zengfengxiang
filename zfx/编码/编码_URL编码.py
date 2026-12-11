"""兼容历史模块名，复用 URL编码 的实现。"""

if __package__:
    from .URL编码 import URL编码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("URL编码.py")))["URL编码"]


def 编码_URL编码(字符串):
    """将中文、空格等转换成 URL 百分号编码，斜杠会保留。

    功能说明:
        将中文、空格等转换成 URL 百分号编码，斜杠会保留。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        字符串 (str): 要进行编码的字符串。

    Returns:
        str | None: 编码后的字符串 (str)。发生异常则返回None
    """
    return _实现(字符串)


编码_URL编码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 中文和空格")
    print(编码_URL编码("上海 天气"))

    print("示例2 · 斜杠分隔的路径")
    print(编码_URL编码("a/b"))

    print("示例3 · 空文本")
    print(编码_URL编码(""))

    print("示例4 · 查询分隔符")
    print(编码_URL编码("a&b=1"))

    print("示例5 · 缺失输入")
    print(编码_URL编码(None))

    print("示例6 · 应用场景：编码搜索框中的中文关键词")
    查询词 = ["上海 天气", "茶 & 咖啡"]
    for 关键词 in 查询词:
        print("搜索路径", "/search?q=" + 编码_URL编码(关键词))
