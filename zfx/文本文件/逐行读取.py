from collections.abc import Generator
from os import PathLike


def 逐行读取(
    文件路径: str | PathLike[str],
    *,
    编码: str = "utf-8",
    保留换行: bool = False,
) -> Generator[str, None, None]:
    """边读文本边交出一行，适合逐条处理大日志或名单。

    功能说明:
        空行也会返回。

    Args:
        文件路径 (str | PathLike[str]): 文本文件路径，可传字符串或 Path。
        编码 (str): 默认 UTF-8。读取带 BOM 的 UTF-8 文件可指定 "utf-8-sig"。
        保留换行 (bool): 默认 False，只去掉行尾换行，保留两侧空格。
            设为 True 时保留文件中原有的换行形式，包括 CRLF、LF 或 CR。

    Yields:
        str: 当前行的文本；保留换行控制是否包含行末换行符。

    Raises:
        TypeError: 保留换行不是布尔值。
        FileNotFoundError: 开始迭代时文件不存在。
        UnicodeDecodeError: 文件字节无法按指定编码解码。

    Notes:
        返回生成器。开始迭代时才打开文件；读完或调用 close() 时释放文件。
        单行仍需能放入内存。提前停止时可用 contextlib.closing 及时关闭。
    """
    if not isinstance(保留换行, bool):
        raise TypeError("保留换行应为布尔值")
    with open(文件路径, encoding=编码, newline="" if 保留换行 else None) as 文件:
        for 行 in 文件:
            yield 行 if 保留换行 else 行.removesuffix("\n")


if __name__ == "__main__":
    from contextlib import closing
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        文件 = Path(临时目录) / "订单.log"
        文件.write_bytes("已付款 A\r\n\n待处理 B".encode("utf-8"))
        空文件 = Path(临时目录) / "空.txt"
        空文件.touch()

        # 示例1：一行一行读取，空行会得到空字符串
        for 行 in 逐行读取(文件):
            print(repr(行))

        # 示例2：空文件没有任何结果
        print(list(逐行读取(空文件)))

        # 示例3：需要分清 CRLF 和 LF 时保留原换行
        print(list(逐行读取(文件, 保留换行=True)))

        # 示例4：只看首行，用完立即释放文件
        with closing(逐行读取(文件)) as 文本:
            print(next(文本, "无记录"))

        # 示例5：区分给错路径与文件没有内容
        try:
            list(逐行读取(Path(临时目录) / "缺少的文件.txt"))
        except FileNotFoundError:
            print("请核对文件路径")

        # 示例6：扫描订单日志，打印待处理记录的行号并汇总数量
        待处理数 = 0
        for 行号, 内容 in enumerate(逐行读取(文件, 编码="utf-8"), start=1):
            if 内容.startswith("待处理"):
                print(行号, 内容)
                待处理数 += 1
        print("待处理订单数", 待处理数)
