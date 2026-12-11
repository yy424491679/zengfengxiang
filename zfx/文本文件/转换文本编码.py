from __future__ import annotations

from pathlib import Path
if __name__ == "__main__" and not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.文本文件"

from shutil import copyfileobj

from ..文件._原子文本 import 原子文本写入


def 转换文本编码(文件路径, 源编码: str, 目标编码: str = "utf-8", *, 输出路径=None) -> Path:
    """按指定源编码读取文本，分块转存成目标编码。

    功能说明:
        省略输出路径时原地转换。

        文件原有的 LF、CRLF、CR 都会保留。读取带 UTF-8 BOM 的文件可用 utf-8-sig 去掉标记；
        写入 utf-8-sig 可生成带 BOM 的文本。编码须明确指定，解码或编码失败会保留原文件。
        返回写入文件的 Path，目标目录须已存在。

    Args:
        文件路径 (str | os.PathLike[str]): 本次读写的文本文件路径。
        源编码 (str): 输入文件原本使用的字符编码。
        目标编码 (str): 结果文件需要使用的字符编码。
        输出路径 (str | os.PathLike[str] | None): 转换结果保存的路径；None 表示原地转换。

    Returns:
        Path: 完成编码转换后的输出文件路径。
    """
    目标 = Path(文件路径 if 输出路径 is None else 输出路径)
    with 原子文本写入(目标, 目标编码, 换行="") as 输出:
        with open(文件路径, encoding=源编码, errors="strict", newline="") as 输入:
            copyfileobj(输入, 输出, length=64 * 1024)
    return 目标


if __name__ == "__main__":
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        源 = 根 / "旧表.txt"
        源.write_bytes("名单\r\n小林\n".encode("gb18030"))
        # 示例1：把旧编码文本另存为 UTF-8
        输出 = 转换文本编码(源, "gb18030", 输出路径=根 / "新表.txt")
        print(输出.read_text(encoding="utf-8"))
        # 示例2：需要 BOM 的接收程序
        print(转换文本编码(输出, "utf-8", "utf-8-sig").read_bytes()[:3])
        # 示例3：转回 UTF-8，同时去掉 BOM
        转换文本编码(输出, "utf-8-sig", "utf-8")
        # 示例4：保留不同的行结束符
        print(转换文本编码(源, "gb18030", 输出路径=输出).read_bytes().count(b"\r\n"))
        # 示例5：中文不能转成 ASCII，旧输出仍可读取
        try:
            转换文本编码(源, "gb18030", "ascii", 输出路径=输出)
        except UnicodeEncodeError:
            print("输出文件仍是之前的 UTF-8 版本")
        # 示例6：整理不同编码的两份报表到统一目录
        归档 = 根 / "归档"
        归档.mkdir()
        for 原表, 编码 in [(源, "gb18030"), (输出, "utf-8")]:
            已存 = 转换文本编码(原表, 编码, 输出路径=归档 / 原表.name)
            print(已存.name, 已存.stat().st_size)
