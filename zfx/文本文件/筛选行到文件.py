from __future__ import annotations

from pathlib import Path
if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.文本文件"

import re

from ..文件._原子文本 import 原子文本写入


def 筛选行到文件(文件路径, 输出路径, 关键词: str, *, 正则: bool = False,
           忽略大小写: bool = False, 反选: bool = False, 编码: str = "utf-8") -> int:
    """把包含关键词的行依次写到输出文件，返回写入行数。

    功能说明:
        可用反选排除匹配行。

        支持正则表达式。行顺序、行末换行保持原样，输入与输出采用同一编码。
        没有匹配时输出空文件。支持原地筛选；全部完成才替换目标，失败抛出异常。

    Args:
        文件路径 (str | os.PathLike[str]): 本次读写的文本文件路径。
        输出路径 (str | os.PathLike[str]): 写入结果的文件路径。
        关键词 (str): 需要匹配的关键词。
        正则 (bool): 是否把关键词作为正则表达式处理。
        忽略大小写 (bool): 是否在匹配时忽略字母大小写。
        反选 (bool): 是否选择未命中关键词的行。
        编码 (str): 用于读写文本的字符编码名称，例如 utf-8。

    Returns:
        int: 实际写入结果文件的行数，没有匹配时为 0。

    Raises:
        TypeError: 关键词须为字符串。
    """
    数量 = 0
    if not isinstance(关键词, str):
        raise TypeError("关键词须为字符串")
    表达式 = re.compile(关键词 if 正则 else re.escape(关键词), re.IGNORECASE if 忽略大小写 else 0)
    with 原子文本写入(输出路径, 编码, 换行="") as 输出, open(文件路径, encoding=编码, newline="") as 输入:
        for 原行 in 输入:
            匹配 = 表达式.search(原行.rstrip("\r\n")) is not None
            if 匹配 != bool(反选):
                输出.write(原行)
                数量 += 1
    return 数量


if __name__ == "__main__":
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        输入, 输出 = 根 / "事件.txt", 根 / "结果.txt"
        输入.write_bytes(b"OK A\nERR B\r\nERR C")
        # 示例1：提取错误行
        print(筛选行到文件(输入, 输出, "ERR"))
        # 示例2：忽略大小写
        print(筛选行到文件(输入, 输出, "err", 忽略大小写=True))
        # 示例3：筛出正常行
        print(筛选行到文件(输入, 输出, "ERR", 反选=True))
        # 示例4：零匹配得到空文件
        print(筛选行到文件(输入, 输出, "missing"), 输出.stat().st_size)
        # 示例5：源文件不存在时，输出保持原样
        try:
            筛选行到文件(根 / "不存在", 输出, "")
        except FileNotFoundError:
            print("请检查源路径")
        # 示例6：原地保留符合错误级别的记录，再预览结果
        保留数 = 筛选行到文件(输入, 输入, r"^(ERR|WARN)\b", 正则=True)
        print("保留记录", 保留数, 输入.read_text(encoding="utf-8").splitlines())
