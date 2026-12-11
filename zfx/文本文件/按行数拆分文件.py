import os
from os import PathLike
from pathlib import Path
from tempfile import TemporaryDirectory


def 按行数拆分文件(
    文件路径: str | PathLike[str],
    输出目录: str | PathLike[str],
    每份行数: int,
    *,
    编码: str = "utf-8",
) -> list[Path]:
    """把一份文本逐行拆成小文件，每份最多指定行数，全部完成后放到一个新目录。

    功能说明:
        在新目录内依次创建分片；最后一份可以少于设定行数。

    Args:
        文件路径 (str | PathLike[str]): 输入文本，保留原有空行、空白和行末换行形式。
        输出目录 (str | PathLike[str]): 一个尚不存在的目录，其父目录须存在。已有目录（包含空目录）会抛出
            FileExistsError。暂存区位于同一父目录，读取或写入失败时自动清理。
        每份行数 (int): 每份包含的最大行数，必须为正整数。最后一份可以较短。
        编码 (str): 输入和每个分片共用的编码。UTF-16 等带文件头的编码会为每份单独写入文件头。

    Returns:
        list[Path]: 按写出顺序返回 Path 列表，文件名从 000001.txt 开始。
        空输入会生成空目录并返回 []。列表只记录路径，正文逐行读写。
    """
    if isinstance(每份行数, bool) or not isinstance(每份行数, int):
        raise TypeError("每份行数应为正整数")
    if 每份行数 < 1:
        raise ValueError("每份行数必须大于零")
    目标 = Path(输出目录)
    if os.path.lexists(目标):
        raise FileExistsError(f"输出路径已经存在：{目标}")

    分片清单 = []
    with TemporaryDirectory(prefix=".zfx-拆分-", dir=目标.parent) as 临时:
        暂存目录 = Path(临时) / "分片"
        暂存目录.mkdir()
        with open(文件路径, encoding=编码, newline="") as 输入:
            for 首行 in 输入:
                名称 = f"{len(分片清单) + 1:06d}.txt"
                with (暂存目录 / 名称).open("x", encoding=编码, newline="") as 输出:
                    输出.write(首行)
                    for _ in range(每份行数 - 1):
                        行 = 输入.readline()
                        if not 行:
                            break
                        输出.write(行)
                分片清单.append(目标 / 名称)

        if os.name == "nt":
            # Windows rename 拒绝已存在的目标，包括在拆分期间新建的空目录。
            暂存目录.rename(目标)
        else:
            # POSIX rename 可替换已有空目录，先排他创建占位目录再发布。
            目标.mkdir()
            try:
                暂存目录.rename(目标)
            except BaseException:
                try:
                    目标.rmdir()
                except OSError:
                    pass  # 如果其他程序放入了文件，保留其内容。
                raise
    return 分片清单


if __name__ == "__main__":
    with TemporaryDirectory() as 目录:
        根 = Path(目录)
        源 = 根 / "订单.txt"
        源.write_bytes("甲\r\n乙\n丙\r丁".encode("utf-8"))

        # 示例1：每两行生成一份
        print(按行数拆分文件(源, 根 / "每两行", 2))

        # 示例2：空文件生成空目录
        空 = 根 / "空.txt"
        空.touch()
        print(按行数拆分文件(空, 根 / "空分片", 3))

        # 示例3：最后一份允许不足指定行数
        分片 = 按行数拆分文件(源, 根 / "每三行", 3)
        print([p.read_text(encoding="utf-8").splitlines() for p in 分片])

        # 示例4：已有目录会得到异常，原有分片仍在
        try:
            按行数拆分文件(源, 根 / "每两行", 1)
        except FileExistsError:
            print("请选择新的输出目录")

        # 示例5：零行无法组成一份
        try:
            按行数拆分文件(源, 根 / "无效", 0)
        except ValueError as 错误:
            print(错误)

        # 示例6：把一份待处理清单拆成几批，分别打印批次号和任务数量
        源.write_text("订单A\n订单B\n订单C\n订单D\n订单E", encoding="utf-8")
        for 批号, 文件 in enumerate(按行数拆分文件(源, 根 / "批次", 2), start=1):
            with 文件.open(encoding="utf-8") as 任务:
                print("批次", 批号, "任务数", sum(1 for _ in 任务))
