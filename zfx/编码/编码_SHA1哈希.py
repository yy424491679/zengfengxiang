"""兼容历史模块名，复用 SHA1哈希 的实现。"""

if __package__:
    from .SHA1哈希 import SHA1哈希 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("SHA1哈希.py")))["SHA1哈希"]


def 编码_SHA1哈希(字符串):
    """对文本的 UTF-8 字节计算 SHA1 摘要，返回小写十六进制文本，可用于对照两段内容。

    功能说明:
        对文本的 UTF-8 字节计算 SHA1 摘要，返回小写十六进制文本，可用于对照两段内容。
        保留旧函数名和关键字参数，详细参数与返回值可用 help() 查看。

    Args:
        字符串 (str): 要进行哈希的字符串。

    Returns:
        str | None: 哈希值 (str)。失败则返回 None
    """
    return _实现(字符串)


编码_SHA1哈希.__doc__ = _实现.__doc__


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(编码_SHA1哈希("Hello"))

    print("示例2 · 中文和表情")
    print(编码_SHA1哈希("中文🙂"))

    print("示例3 · 空文本")
    print(编码_SHA1哈希(""))

    print("示例4 · 含有换行")
    print(编码_SHA1哈希("A\nB"))

    print("示例5 · 缺失输入")
    print(编码_SHA1哈希(None))

    print("示例6 · 应用场景：对比两次导出的清单，找出改过的字段")
    旧清单 = {"标题": "周报", "副标题": "第2期"}
    新清单 = {"标题": "周报", "副标题": "第3期"}
    已变更 = []
    for 字段, 新文本 in 新清单.items():
        if 编码_SHA1哈希(旧清单[字段]) != 编码_SHA1哈希(新文本):
            已变更.append(字段)
    print("有变化的字段", 已变更)
