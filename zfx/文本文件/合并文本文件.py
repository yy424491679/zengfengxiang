from collections.abc import Iterable
from os import PathLike
from pathlib import Path

if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.文本文件"

from ..文件._原子文本 import 原子文本写入


def 合并文本文件(
    文件列表: Iterable[str | PathLike[str]],
    输出路径: str | PathLike[str],
    *,
    编码: str = "utf-8",
    换行符: str = "\n",
) -> int:
    """按提供的顺序把多份文本合并成一个文件，返回实际写出的行数。

    功能说明:
        按文件列表的顺序逐行写入同一个结果文件，按选定形式写入行尾换行。

    Args:
        文件列表 (Iterable[str | PathLike[str]]): 路径的列表或迭代器。每次只打开一份输入文件。
        输出路径 (str | PathLike[str]): 父目录须已存在。可以把原输出文件也放进输入清单。
        编码 (str): 输入、输出共用的编码。带 BOM 的 UTF-8 用 "utf-8-sig"。
        换行符 (str): 使用 "\\n"、"\\r\\n" 或 "\\r"。每条逻辑行（含末行）都写出一个换行符；
            一份文件末尾缺少换行也不会和下一份的首行粘在一起。

    Returns:
        int: 按输入实际行数计数。保留空行和行内空白，空文件贡献 0 行。
        空清单生成空文件。某份文件不存在、解码或写入失败时抛出异常，原输出内容保留。
    """
    if isinstance(文件列表, (str, bytes, PathLike)):
        raise TypeError("文件列表应为一组路径，例如 [第一份, 第二份]")
    if 换行符 not in ("\n", "\r\n", "\r"):
        raise ValueError("换行符应为 LF、CRLF 或 CR")
    数量 = 0
    with 原子文本写入(输出路径, 编码, 换行="") as 输出:
        for 路径 in 文件列表:
            with open(路径, encoding=编码) as 输入:
                for 行 in 输入:
                    输出.write(行.removesuffix("\n"))
                    输出.write(换行符)
                    数量 += 1
    return 数量


if __name__ == "__main__":
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 目录:
        根 = Path(目录)
        上午, 下午, 输出 = (根 / 名称 for 名称 in ["上午.txt", "下午.txt", "合计.txt"])
        上午.write_bytes("苹果\n梨".encode("utf-8"))
        下午.write_bytes("橙子\n".encode("utf-8"))

        # 示例1：即使上午末行没有换行也能正确衔接
        print(合并文本文件([上午, 下午], 输出), 输出.read_text(encoding="utf-8"))

        # 示例2：空清单也能生成空输出
        print(合并文本文件([], 输出), 输出.stat().st_size)

        # 示例3：指定 Windows 风格的换行
        print(合并文本文件([上午], 输出, 换行符="\r\n"), 输出.read_bytes())

        # 示例4：保留源文件中的空行
        下午.write_bytes(b"\n\n")
        print(合并文本文件([下午], 输出), repr(输出.read_text(encoding="utf-8")))

        # 示例5：遇到缺失的输入，原有合并结果仍可读取
        try:
            合并文本文件([上午, 根 / "不存在.txt"], 输出)
        except FileNotFoundError:
            print("未完成合并，仍有上次的结果", repr(输出.read_text(encoding="utf-8")))

        # 示例6：按日期汇总几日的记录，生成可直接交给下一步读取的清单
        for 日期, 内容 in [("01", "订单A"), ("02", "订单B\n订单C")]:
            (根 / f"日报{日期}.log").write_text(内容, encoding="utf-8")
        总数 = 合并文本文件(sorted(根.glob("日报*.log")), 输出)
        print("汇总", 总数, "条", 输出.read_text(encoding="utf-8").splitlines())
