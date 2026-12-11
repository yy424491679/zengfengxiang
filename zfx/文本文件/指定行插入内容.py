from pathlib import Path

if not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from zfx.文件._原子文本 import 原子文本写入
from operator import index
from sys import maxsize


def 指定行插入内容(文件路径, 行号, 内容):
    """在文本文件的指定行前插入内容。

    功能说明:
        - 逐行读取 UTF-8 文本；
        - 在指定行号前插入一行新内容；
        - 行号从 1 开始计数；
        - 插入后写回原文件；
        - 操作成功返回 True，失败返回 False。
        - 先写同目录临时文件，完成后替换原件；读取、转换或写入失败时保留原内容。

    Args:
        文件路径 (str): 要操作的文本文件路径。
        行号 (int): 插入位置的行号，从 1 开始。
        内容 (str): 要插入的文本内容，函数会自动补充行尾换行符。

    Returns:
        bool:
            - True  : 插入成功。
            - False : 插入失败或发生异常。

    Notes:
        适用文件：
            - 本函数按 UTF-8 普通文本方式读取或写入文件，不限制文件后缀。
            - 常见可处理后缀包括 .txt、.csv、.tsv、.log、.json、.jsonl、.md、.ini、.conf、.yaml、.xml，以及 .py、.js、.html、.css 等代码文本文件。
            - .docx、.xlsx、.pdf、图片、压缩包等非纯文本文件，不适合直接使用本函数处理。

        - 文件按 UTF-8 编码读取和写入；
        - 行号大于文件总行数时，会插入到文件末尾。
    """
    try:
        位置 = index(行号 - 1)
        if not -maxsize - 1 <= 位置 <= maxsize:
            return False
        新增行 = 内容 + "\n"
        with 原子文本写入(文件路径, "utf-8") as 输出, open(文件路径, encoding="utf-8") as 输入:
            if 位置 < 0:
                # 延续列表 insert 的负索引用法，以文件末尾为基准定位。
                位置 = max(0, sum(1 for _ in 输入) + 位置)
                输入.seek(0)
            已插入 = False
            for 序号, 行 in enumerate(输入):
                if 序号 == 位置:
                    输出.write(新增行)
                    已插入 = True
                输出.write(行)
            if not 已插入:
                输出.write(新增行)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        print("===== 示例1：在指定行前插入内容 =====")
        文件 = Path(临时目录) / "数据.txt"
        文件.write_text("第一行\n第三行\n", encoding="utf-8")
        print("结果:", 指定行插入内容(str(文件), 2, "第二行"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例2：插入到第一行前 =====")
        文件.write_text("B\nC\n", encoding="utf-8")
        print("结果:", 指定行插入内容(str(文件), 1, "A"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例3：行号超过总行数时插入末尾 =====")
        文件.write_text("A\nB\n", encoding="utf-8")
        print("结果:", 指定行插入内容(str(文件), 99, "C"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例4：插入空字符串 =====")
        文件.write_text("A\nB\n", encoding="utf-8")
        print("结果:", 指定行插入内容(str(文件), 2, ""))
        print("文件内容:", repr(文件.read_text(encoding="utf-8")))

        print("\n===== 示例5：文件不存在 =====")
        不存在文件 = Path(临时目录) / "不存在.txt"
        print("结果:", 指定行插入内容(str(不存在文件), 1, "内容"))

        print("\n===== 示例6：应用场景-在任务队列顶部插入紧急任务 =====")
        文件 = Path(临时目录) / "任务队列.txt"
        文件.write_text("普通任务A\n普通任务B\n", encoding="utf-8")
        print("结果:", 指定行插入内容(str(文件), 1, "紧急任务"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))
