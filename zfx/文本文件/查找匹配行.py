from __future__ import annotations

from pathlib import Path
if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.文本文件"

from collections.abc import Iterator
import re


def 查找匹配行(文件路径, 关键词: str, *, 正则: bool = False, 忽略大小写: bool = False,
          反选: bool = False, 编码: str = "utf-8", 保留换行: bool = False) -> Iterator[tuple[int, str]]:
    """在一个文本中逐行搜索，返回匹配的原始行号和内容。

    功能说明:
        第一行的行号为 1。

        关键词默认按普通文字查找，正则=True 时按正则表达式匹配单行正文。
        反选=True 用于找出未匹配的行。空关键词匹配所有行。保留换行只影响返回的内容。
        逐项迭代时才读取文件，路径、编码和正则错误会抛给调用方。

    Args:
        文件路径 (str | os.PathLike[str]): 本次读写的文本文件路径。
        关键词 (str): 待查找的文字，启用正则时填正则表达式。
        正则 (bool): 是否把关键词作为正则表达式处理。
        忽略大小写 (bool): 是否在匹配时忽略字母大小写。
        反选 (bool): 是否选择未命中关键词的行。
        编码 (str): 用于读写文本的字符编码名称，例如 utf-8。
        保留换行 (bool): 是否保留原有的换行符。

    Yields:
        tuple[int, str]: 原文件的行号（从 1 开始）和对应行。

    Raises:
        TypeError: 关键词须为字符串。
    """
    if not isinstance(关键词, str):
        raise TypeError("关键词须为字符串")
    表达式 = re.compile(关键词 if 正则 else re.escape(关键词), re.IGNORECASE if 忽略大小写 else 0)
    with open(文件路径, encoding=编码, newline="") as 行流:
        for 行号, 原行 in enumerate(行流, 1):
            正文 = 原行.rstrip("\r\n")
            匹配 = 表达式.search(正文) is not None
            if 匹配 != bool(反选):
                yield 行号, 原行 if 保留换行 else 正文


if __name__ == "__main__":
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        日志 = 根 / "运行.log"
        日志.write_bytes(b"OK task=3\r\nerror task=7\nWARN task=9")
        # 示例1：查看关键词和原始行号
        print(list(查找匹配行(日志, "task")))
        # 示例2：忽略大小写
        print(list(查找匹配行(日志, "ERROR", 忽略大小写=True)))
        # 示例3：保留没有出现关键词的行
        print(list(查找匹配行(日志, "task", 反选=True)))
        # 示例4：空关键词，原样保留行结束符
        print(list(查找匹配行(日志, "", 保留换行=True)))
        # 示例5：正则表达式写错会报错
        try:
            list(查找匹配行(日志, "[", 正则=True))
        except re.error as 错误:
            print(错误)
        # 示例6：列出日报中所有需要复查的行
        待核查 = 查找匹配行(日志, r"^(error|warn)\s", 正则=True, 忽略大小写=True)
        for 行号, 内容 in 待核查:
            print(f"请检查原文件第{行号}行", 内容)
