from __future__ import annotations

from pathlib import Path
if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.文本文件"

import os
from collections.abc import Iterable
from itertools import chain
from shutil import copyfileobj
from threading import Lock

from ..文件._原子文本 import 原子文本写入
from .._文本去重索引 import 去重索引

_写入锁 = Lock()


def 追加不重复行(文件路径, 新行: Iterable[str], *, 编码: str = "utf-8",
           使用磁盘索引: bool = False) -> int:
    """把旧文件中还没有的行追加到末尾。

    功能说明:
        返回实际新增行数，适合维护只记录一次的名单。

        按整行文字精确判断，空格和大小写有意义。允许空行。每个输入元素是一行文字，
        可带一个行末换行。旧文件中原有的重复记录保持原样，新增记录保留首次出现顺序。
        目标不存在时，有新行才创建文件。非法数据、磁盘或编码错误会抛出异常并保留原件。
        读取和复制旧文件均逐行或分块。有新增时才复制整份旧文件。默认内存消耗随不同记录数增长；
        不同行很多时可设 使用磁盘索引=True，在临时 SQLite 数据库中登记已见记录。
        同一进程内，本函数的写入依次执行。多个进程或其他写入工具修改同一文件时请安排单一写入者。

    Args:
        文件路径 (str | os.PathLike[str]): 本次读写的文本文件路径。
        新行 (Iterable[str]): 依次提供要检查并追加的文本行。
        编码 (str): 用于读写文本的字符编码名称，例如 utf-8。
        使用磁盘索引 (bool): 是否把去重索引放入临时 SQLite 文件，以减少内存占用。

    Returns:
        int: 去重后实际追加到文件的行数，没有新增时为 0。

    Raises:
        TypeError: 新行应为一组字符串，例如 ['甲', '乙']；每条记录须为字符串。
        ValueError: 每条记录只能包含一行文字。
    """
    if isinstance(新行, (str, bytes)):
        raise TypeError("新行应为一组字符串，例如 ['甲', '乙']")
    目标 = Path(文件路径)
    with _写入锁, 去重索引(使用磁盘索引) as 首次出现:
        换行符 = os.linesep
        需要分行 = False
        try:
            旧文件 = 目标.open(encoding=编码, newline="")
        except FileNotFoundError:
            旧文件存在 = False
        else:
            旧文件存在 = True
            with 旧文件:
                for 行 in 旧文件:
                    正文 = 行.rstrip("\r\n")
                    首次出现(正文)
                    结尾 = 行[len(正文):]
                    if 结尾:
                        换行符 = 结尾
                    需要分行 = not 结尾

        def 逐个新行():
            for 行 in 新行:
                if not isinstance(行, str):
                    raise TypeError("每条记录须为字符串")
                if 行.endswith("\r\n"):
                    正文 = 行[:-2]
                elif 行.endswith(("\r", "\n")):
                    正文 = 行[:-1]
                else:
                    正文 = 行
                if "\n" in 正文 or "\r" in 正文:
                    raise ValueError("每条记录只能包含一行文字")
                if 首次出现(正文):
                    yield 正文

        候选 = 逐个新行()
        首条 = next(候选, None)
        if 首条 is None:
            return 0
        with 原子文本写入(目标, 编码, 换行="") as 输出:
            if 旧文件存在:
                with 目标.open(encoding=编码, newline="") as 输入:
                    copyfileobj(输入, 输出, length=64 * 1024)
            if 需要分行:
                输出.write(换行符)
            数量 = 0
            for 正文 in chain((首条,), 候选):
                输出.write(正文 + 换行符)
                数量 += 1
        return 数量


if __name__ == "__main__":
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        名单 = 根 / "名单.txt"
        # 示例1：新文件只写入一次相同姓名
        print(追加不重复行(名单, ["小李", "小周", "小李"]))
        # 示例2：再次导入同一批
        print(追加不重复行(名单, ["小李", "小周"]))
        # 示例3：可传入生成器
        print(追加不重复行(名单, (f"用户{号}" for 号 in range(3))))
        # 示例4：旧文件没有末尾换行也能正确追加
        名单.write_bytes(b"A\r\nB")
        print(追加不重复行(名单, ["B", "C"]), 名单.read_bytes())
        # 示例5：一条记录中夹带其他行时停止写入
        try:
            追加不重复行(名单, ["D", "E\nF"])
        except ValueError as 错误:
            print(错误)
        # 示例6：合并连续三天的新增会员，统计每天首次登记数
        for 日期, 新会员 in [("周一", ["甲", "乙"]), ("周二", ["乙", "丙"]), ("周三", ["甲"])]:
            新增 = 追加不重复行(名单, 新会员, 使用磁盘索引=True)
            print(日期, "新增", 新增)
