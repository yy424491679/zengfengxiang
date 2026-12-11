"""兼容历史模块名，复用 Unicode解码 的实现。"""

if __package__:
    from .Unicode解码 import Unicode解码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("Unicode解码.py")))["Unicode解码"]


def 编码_Unicode解码(编码列表):
    """将一组 Unicode 整数码位还原成连续的文字，编号越界返回 None。

    功能说明:
        将一组 Unicode 整数码位还原成连续的文字，编号越界返回 None。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        编码列表 (list[int]): 要进行解码的 Unicode 码列表。

    Returns:
        str | None: 解码后的字符串 (str)。失败则返回None
    """
    return _实现(编码列表)


编码_Unicode解码.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 英文码位")
    print(编码_Unicode解码([65, 66]))

    print("示例2 · 中文码位")
    print(编码_Unicode解码([20013, 25991]))

    print("示例3 · 空列表")
    print(编码_Unicode解码([]))

    print("示例4 · 表情码位")
    print(编码_Unicode解码([0x1F642]))

    print("示例5 · 越界码位")
    print(编码_Unicode解码([-1]))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = [[21551, 21160], [20572, 27490]]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = 编码_Unicode解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
