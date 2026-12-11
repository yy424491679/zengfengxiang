"""查看日志的最后几行。"""

import codecs
import os
import re
from collections import deque
from pathlib import Path


def 读取日志末尾(路径: str | os.PathLike, 行数: int = 20, *, 编码: str = "utf-8-sig") -> list[str]:
    """读出日志末尾指定行数，按从旧到新的顺序返回，每行去掉换行符。

    功能说明:
        支持 LF、CRLF 和 CR 换行，空行会保留。行数为 0 返回空列表，负数报错。
        UTF-8、ASCII、GBK 和 GB18030 文件从末尾向前分块定位。其他编码从头逐行解码，
        只保留最后指定行数。返回内容本身占用的内存取决于这些行的长度。

    Args:
        路径 (str | os.PathLike): 要读取的日志文件路径。
        行数 (int): 从文件末尾读取的最大行数，0 返回空列表。
        编码 (str): 读取日志时使用的字符编码，默认 utf-8-sig，允许文件开头带 BOM。

    Returns:
        list[str]: 最近各行的文字，顺序从旧到新，每行去掉行尾换行符。

    Raises:
        TypeError: 行数不是整数。
        ValueError: 行数为负数。
        OSError: 文件不存在或不能读取。
        LookupError: 无法识别编码名称。
        UnicodeDecodeError: 文件内容无法按指定编码解读。
    """
    if not isinstance(行数, int) or isinstance(行数, bool):
        raise TypeError("行数必须是整数")
    if 行数 < 0:
        raise ValueError("行数不能为负数")
    if 行数 == 0:
        return []
    文件 = Path(路径)
    编码名 = codecs.lookup(编码).name
    if 编码名 not in {"utf-8", "utf-8-sig", "ascii", "gbk", "gb18030"}:
        with 文件.open(encoding=编码) as 来源:
            return [行.removesuffix("\n") for 行 in deque(来源, maxlen=行数)]

    with 文件.open("rb") as 来源:
        末尾 = 来源.seek(0, os.SEEK_END)
        if not 末尾:
            return []
        来源.seek(末尾 - 1)
        # 末尾的换行符用于结束最后一行，并没有额外产生空行。
        剩余 = 行数 + int(来源.read(1) in (b"\r", b"\n"))
        位置 = 末尾
        下一块首字节 = b""
        起点 = 0
        while 位置 > 0 and 剩余:
            长度 = min(位置, 65536)
            位置 -= 长度
            来源.seek(位置)
            块 = 来源.read(长度)
            # 多看右邻一字节，跨块的 CRLF 也只把 LF 算作一次换行。
            断点 = [项.start() for 项 in re.finditer(br"\n|\r(?!\n)", 块 + 下一块首字节)
                  if 项.start() < len(块)]
            if 剩余 <= len(断点):
                起点 = 位置 + 断点[-剩余] + 1
                break
            剩余 -= len(断点)
            下一块首字节 = 块[:1]
        来源.seek(起点)
        解码方式 = "utf-8" if 起点 and 编码名 == "utf-8-sig" else 编码
        文本 = 来源.read(末尾 - 起点).decode(解码方式)
    if not 文本:
        return []
    各行 = 文本.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    if 各行[-1] == "":
        各行.pop()
    return 各行


if __name__ == "__main__":
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 目录:
        文件 = Path(目录) / "服务.log"
        文件.write_bytes("启动\r\n检查\r\n\r\n保存\r\n完成".encode("utf-8-sig"))

        # 示例1：查看最新两行。
        print(读取日志末尾(文件, 2))

        # 示例2：所需行数超过文件实际长度时返回全部。
        print(读取日志末尾(文件, 100))

        # 示例3：选定零行。
        print(读取日志末尾(文件, 0))

        # 示例4：在末尾三行中保留实际的空白行。
        print(读取日志末尾(文件, 3))

        # 示例5：负数会报告参数错误。
        try:
            读取日志末尾(文件, -1)
        except ValueError as 错误:
            print(错误)

        # 示例6：在旧系统的 UTF-16 日志里检查最近十行是否出现错误。
        文件.write_text("INFO 启动\nERROR 写入失败\nINFO 稍后重试\n", encoding="utf-16")
        最近 = 读取日志末尾(文件, 10, 编码="utf-16")
        print([行 for 行 in 最近 if 行.startswith("ERROR")])
