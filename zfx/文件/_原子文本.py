"""先完整写入同目录临时文件，再提交文本内容。"""

import os
import stat
import tempfile
from contextlib import contextmanager

if __package__:
    from ._Windows访问权限 import 复制Windows访问权限
else:
    from _Windows访问权限 import 复制Windows访问权限


@contextmanager
def 原子文本写入(目标, 编码, *, 换行=None):
    # 旧入口使用 open，会写入符号链接所指向的文件。
    """先完整写好文本，再将其替换到目标路径。

    功能说明:
        先把新内容写入同目录的临时文件，写入成功后再替换目标，编码或提交失败时保留原有文本。

    Args:
        目标 (str | os.PathLike[str]): 接收结果的目标路径。
        编码 (str): 用于读写文本的编码名称。
        换行 (str | None): 写入文本流时的换行处理方式，与 open 的 newline 参数一致。

    Returns:
        ContextManager[TextIO]: 在 with 块中提供可写文本流；正常退出后提交内容。

    Raises:
        OSError: 目标不是普通文件、权限不足或提交失败。
        UnicodeEncodeError: 待写文本无法用选定编码保存。
    """
    目标 = os.path.realpath(目标)
    try:
        模式 = os.stat(目标).st_mode
    except FileNotFoundError:
        模式 = None
    if 模式 is not None:
        if not stat.S_ISREG(模式):
            raise OSError("目标不是普通文件")
        if not os.access(目标, os.W_OK):
            raise PermissionError("目标文件不可写")
    临时文件 = tempfile.NamedTemporaryFile(mode="w", encoding=编码, newline=换行, dir=os.path.dirname(目标),
                                         prefix=".zfx-", delete=False)
    try:
        with 临时文件:
            if 模式 is not None and os.name == "nt":
                复制Windows访问权限(目标, 临时文件.name)
            yield 临时文件
        if 模式 is not None:
            os.chmod(临时文件.name, stat.S_IMODE(模式))
        os.replace(临时文件.name, 目标)
    except BaseException:
        # 替换成功后临时名已释放；只在写入或提交失败时清理。
        try:
            os.unlink(临时文件.name)
        except FileNotFoundError:
            pass
        raise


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
        print("示例1：完整替换文本")
        with 原子文本写入(文件, "utf-8") as 流:
            流.write("更新订单")
        print(文件.read_text(encoding="utf-8"))

        print("示例2：创建新文件")
        with 原子文本写入(缺失, "utf-8") as 流:
            流.write("新记录")
        print(缺失.exists())

        print("示例3：提交空内容")
        with 原子文本写入(空文件, "utf-8"):
            pass
        print(空文件.stat().st_size)

        print("示例4：写入异常时保留旧文本")
        try:
            with 原子文本写入(文件, "ascii") as 流:
                流.write("中文")
        except UnicodeError:
            print(文件.read_text(encoding="utf-8"))

        print("示例5：目录不能作为文本文件")
        try:
            with 原子文本写入(根目录, "utf-8"):
                pass
        except OSError as 错误:
            print(错误)

        print("示例6：应用场景：一次提交整份交接清单")
        with 原子文本写入(文件, "utf-8") as 流:
            for 班次 in ("早班", "晚班"):
                流.write(f"{班次}：已完成\n")
        print(文件.read_text(encoding="utf-8"))
