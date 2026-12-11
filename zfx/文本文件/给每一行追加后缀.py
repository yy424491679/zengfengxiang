from pathlib import Path

if not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from zfx.文件._原子文本 import 原子文本写入


def 给每一行追加后缀(文件路径: str, 后缀: str) -> bool:
    """给文本文件中的每一行末尾追加固定后缀。

    功能说明:
        - 这个函数用于给文本文件的每一行末尾追加同一段内容。
        - 函数会保留原来的行顺序，并把处理后的结果写回原文件。
        - 空行也会追加后缀，如果不想处理空行，可以先使用删除空行类函数。
        - 常用于给账号、链接、关键词、任务记录统一追加状态标记。
        - 先写同目录临时文件，完成后替换原件；读取、转换或写入失败时保留原内容。

    Args:
        文件路径 (str): 要处理的文本文件路径。
        后缀 (str): 要追加到每一行末尾的固定内容。

    Returns:
        bool: 处理成功返回 ``True``；失败时返回 ``False``。

    Notes:
        适用文件：
            - 本函数按 UTF-8 普通文本方式读取或写入文件，不限制文件后缀。
            - 常见可处理后缀包括 .txt、.csv、.tsv、.log、.json、.jsonl、.md、.ini、.conf、.yaml、.xml，以及 .py、.js、.html、.css 等代码文本文件。
            - .docx、.xlsx、.pdf、图片、压缩包等非纯文本文件，不适合直接使用本函数处理。
    """
    try:
        if not isinstance(后缀, str):
            return False
        with 原子文本写入(文件路径, "utf-8") as 输出, open(文件路径, encoding="utf-8") as 输入:
            for 行 in 输入:
                输出.write(行.removesuffix("\n") + 后缀 + "\n")
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        print("===== 示例1：给每行追加普通后缀 =====")
        文件 = Path(临时目录) / "账号.txt"
        文件.write_text("账号A\n账号B\n账号C\n", encoding="utf-8")
        print("结果:", 给每一行追加后缀(str(文件), "----待处理"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例2：追加空后缀 =====")
        文件.write_text("A\nB\n", encoding="utf-8")
        print("结果:", 给每一行追加后缀(str(文件), ""))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例3：空文件 =====")
        文件 = Path(临时目录) / "空文件.txt"
        文件.write_text("", encoding="utf-8")
        print("结果:", 给每一行追加后缀(str(文件), "----完成"))
        print("文件内容:", repr(文件.read_text(encoding="utf-8")))

        print("\n===== 示例4：后缀不是字符串 =====")
        文件 = Path(临时目录) / "错误.txt"
        文件.write_text("A\nB\n", encoding="utf-8")
        print("结果:", 给每一行追加后缀(str(文件), 123))

        print("\n===== 示例5：文件不存在 =====")
        文件 = Path(临时目录) / "不存在.txt"
        print("结果:", 给每一行追加后缀(str(文件), "----完成"))

        print("\n===== 示例6：应用场景-给任务统一追加完成标记 =====")
        文件 = Path(临时目录) / "任务.txt"
        文件.write_text("任务A\n任务B\n任务C\n", encoding="utf-8")
        print("结果:", 给每一行追加后缀(str(文件), "----已完成"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))
