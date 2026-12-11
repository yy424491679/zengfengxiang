"""按行读取结构化日志文件。"""

import json
import os
from collections.abc import Iterator
from pathlib import Path


def 逐行读取JSON日志(
    路径: str | os.PathLike, *, 编码: str = "utf-8-sig", 跳过坏行: bool = False
) -> Iterator[tuple[int, dict]]:
    """逐行读取 JSON Lines 日志，每次返回原文件的行号和这一行的字典。

    功能说明:
        第一行编号为 1，空白行自动略过。遇到损坏的 JSON 或非对象时默认抛出 ValueError，
        提示路径和行号。跳过坏行=True 时继续处理后面的记录。编码错误、文件访问错误
        仍会抛出。遍历结束自动关闭文件，若提前退出可使用 contextlib.closing。

    Args:
        路径 (str | os.PathLike): 要读取的日志文件路径。
        编码 (str): 逐行解码时使用的字符编码，默认为 utf-8-sig。
        跳过坏行 (bool): 是否略过 JSON 语法无效或顶层值不为对象的行。

    Yields:
        tuple[int, dict]: 原始行号（从 1 起）与解析出的 JSON 对象。

    Raises:
        ValueError: 遍历遇到无效 JSON 或顶层值不是对象，且未开启跳过坏行；错误消息包含路径和行号。
        OSError: 文件不存在或不能读取。
        LookupError: 无法识别编码名称。
        UnicodeDecodeError: 文件无法按指定编码解读，即使允许跳过坏行也会抛出。
    """
    文件 = Path(路径)

    def 拒绝非有限数(常量):
        raise ValueError(f"JSON 中不能包含 {常量}")

    with 文件.open(encoding=编码) as 来源:
        for 行号, 文本 in enumerate(来源, 1):
            if not 文本.strip():
                continue
            try:
                数据 = json.loads(文本, parse_constant=拒绝非有限数)
                if not isinstance(数据, dict):
                    raise ValueError("每行应为一个 JSON 对象")
            except ValueError as 错误:
                if 跳过坏行:
                    continue
                raise ValueError(f"{文件} 第 {行号} 行无效：{错误}") from 错误
            yield 行号, 数据


if __name__ == "__main__":
    from contextlib import closing
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 目录:
        文件 = Path(目录) / "服务.jsonl"
        文件.write_text('{"级别":"INFO","消息":"启动"}\n\n{"级别":"ERROR","消息":"超时"}\n', encoding="utf-8")

        # 示例1：按原来的行号显示记录。
        print(list(逐行读取JSON日志(文件)))

        # 示例2：只找报错的行。
        print([号 for 号, 项 in 逐行读取JSON日志(文件) if 项["级别"] == "ERROR"])

        # 示例3：只读第一条就关闭文件。
        with closing(逐行读取JSON日志(文件)) as 各行:
            print(next(各行, None))

        # 示例4：损坏的行会提示所在位置。
        文件.write_text('{"级别":"INFO"}\n错误\n[]\n{"级别":"DEBUG"}\n', encoding="utf-8")
        try:
            print(list(逐行读取JSON日志(文件)))
        except ValueError as 错误:
            print(错误)

        # 示例5：跳过损坏行和数组，继续保留后面的对象。
        print(list(逐行读取JSON日志(文件, 跳过坏行=True)))

        # 示例6：逐行统计一份旧系统输出的 GBK 日志。
        from collections import Counter

        文件.write_text('{"级别":"信息"}\n{"级别":"错误"}\n{"级别":"信息"}', encoding="gbk")
        计数 = Counter(项["级别"] for 号, 项 in 逐行读取JSON日志(文件, 编码="gbk"))
        print(dict(计数))
