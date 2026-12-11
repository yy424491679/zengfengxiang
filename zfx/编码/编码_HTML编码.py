"""兼容历史模块名，复用 HTML编码 的实现。"""

if __package__:
    from .HTML编码 import HTML编码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("HTML编码.py")))["HTML编码"]


def 编码_HTML编码(字符串):
    """将网页文本中的与号、尖括号和引号换成 HTML 字符引用，例如 < 变为 &lt;。

    功能说明:
        将网页文本中的与号、尖括号和引号换成 HTML 字符引用，例如 < 变为 &lt;。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        字符串 (str): 要进行编码的字符串。

    Returns:
        str | None: 编码后的 HTML 字符串 (str)。失败则返回 None
    """
    return _实现(字符串)


编码_HTML编码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 转换与号")
    print(编码_HTML编码("A&B"))

    print("示例2 · 含有标签的文本")
    print(编码_HTML编码("<p>中文</p>"))

    print("示例3 · 空文本")
    print(编码_HTML编码(""))

    print("示例4 · 属性引号")
    print(编码_HTML编码('"带引号"'))

    print("示例5 · 缺失输入")
    print(编码_HTML编码(None))

    print("示例6 · 应用场景：把用户输入转换为可放入网页的文本")
    评论列表 = ["今天 < 30℃", "A & B"]
    for 评论 in 评论列表:
        print("<p>" + 编码_HTML编码(评论) + "</p>")
