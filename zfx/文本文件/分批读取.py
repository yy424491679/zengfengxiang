from __future__ import annotations

from pathlib import Path
if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.文本文件"

from collections.abc import Iterator
from itertools import islice


def 分批读取(文件路径, 每批行数: int = 1000, *, 编码: str = "utf-8", 保留换行: bool = False) -> Iterator[list[str]]:
    """每次交出一小批文本行，适合分批处理大名单。

    功能说明:
        最后不足一批的行也会交出。

        每批行数须为正整数。默认去掉行末换行，保留行内空格与空行。
        返回惰性迭代器。空文件不产生批次，路径或解码错误在读取时抛出。
        提前退出且需要马上关闭文件时，用 contextlib.closing 管理迭代器。

    Args:
        文件路径 (str | os.PathLike[str]): 本次读写的文本文件路径。
        每批行数 (int): 每批最多读取多少行，必须为正整数。
        编码 (str): 用于读写文本的字符编码名称，例如 utf-8。
        保留换行 (bool): 是否保留原有的换行符。

    Yields:
        list[str]: 一批按原顺序读取的文本行，最后一批可以更短。

    Raises:
        ValueError: 每批行数必须是正整数。
        TypeError: 保留换行应为布尔值。
    """
    if isinstance(每批行数, bool) or not isinstance(每批行数, int) or 每批行数 < 1:
        raise ValueError("每批行数必须是正整数")
    if not isinstance(保留换行, bool):
        raise TypeError("保留换行应为布尔值")
    with open(文件路径, encoding=编码, newline="" if 保留换行 else None) as 输入:
        while 一批 := list(islice(输入, 每批行数)):
            yield 一批 if 保留换行 else [行.removesuffix("\n") for 行 in 一批]


if __name__ == "__main__":
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        样本 = 根 / "名单.txt"
        样本.write_bytes("甲\n\n乙\n丙".encode())
        # 示例1：每两行交付一批
        print(list(分批读取(样本, 2)))
        # 示例2：保留文件里的换行
        print(next(分批读取(样本, 2, 保留换行=True)))
        # 示例3：超过文件行数的整批一次交付
        print(list(分批读取(样本, 50)))
        # 示例4：空文件没有任何一批
        空表 = 根 / "空.txt"
        空表.touch()
        print(list(分批读取(空表)))
        # 示例5：拒绝零行一批
        try:
            list(分批读取(样本, 0))
        except ValueError as 错误:
            print(错误)
        # 示例6：分批统计实际登记人数，略过空白行
        总人数 = 0
        for 批次, 名单 in enumerate(分批读取(样本, 2), 1):
            有效人数 = sum(bool(姓名.strip()) for 姓名 in 名单)
            总人数 += 有效人数
            print(批次, 有效人数)
        print("合计", 总人数)
