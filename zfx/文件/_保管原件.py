
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.文件"

import os
import tempfile
from contextlib import contextmanager
from ._提交 import _提交


@contextmanager
def _保管原件(源):
    """在移动过程中暂时保管源文件。

    功能说明:
        将待移动的原件临时放在同一磁盘的私有目录中；失败时尽量还原到开始时的位置。

    Args:
        源 (str | os.PathLike[str]): 待暂存或移动的源文件路径。

    Returns:
        ContextManager[str]: 在 with 块中给出原件的临时路径。退出时若原件仍在且原路径空闲，会尝试还原。

    Notes:
        还原失败时会保留临时目录，供人工恢复。
    """
    保管目录 = tempfile.mkdtemp(prefix="zfx-移动待恢复-", dir=os.path.dirname(os.path.abspath(源)))
    原件 = os.path.join(保管目录, "原件")
    try:
        os.rename(源, 原件)
        yield 原件
    finally:
        if os.path.lexists(原件) and not os.path.lexists(源):
            try:
                _提交(原件, 源, False)
            except OSError:
                # 原路径被其他任务占用或无法写回时，两份数据均保留，供调用方恢复。
                pass
        if not os.path.lexists(原件):
            os.rmdir(保管目录)


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        文件 = 根目录 / "订单.txt"
        文件.write_text("已付款\n", encoding="utf-8")
        空文件 = 根目录 / "空.txt"
        空文件.touch()
        缺失 = 根目录 / "不存在.txt"
        print("示例1：暂存并查看原件")
        with _保管原件(文件) as 原件:
            print(Path(原件).read_text(encoding="utf-8"))

        print("示例2：退出时若未提交会还原")
        with _保管原件(文件) as 原件:
            print(Path(原件).is_file())
        print(文件.exists())

        print("示例3：暂存零字节文件")
        with _保管原件(空文件) as 原件:
            print(Path(原件).stat().st_size)

        print("示例4：源文件不存在")
        try:
            with _保管原件(缺失):
                pass
        except OSError as 错误:
            print(错误)

        print("示例5：操作中断也要恢复")
        try:
            with _保管原件(文件):
                raise RuntimeError("演示中断")
        except RuntimeError:
            print("源已还原", 文件.exists())

        print("示例6：应用场景：确认日报后提交到新的文件名")
        归档 = 根目录 / "归档.txt"
        with _保管原件(文件) as 原件:
            Path(原件).rename(归档)
        print(归档.read_text(encoding="utf-8"))
