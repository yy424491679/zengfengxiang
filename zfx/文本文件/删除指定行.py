from pathlib import Path

if not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from zfx.文件._原子文本 import 原子文本写入
from operator import index


def 删除指定行(文件路径, 行号):
    """删除文本文件中的指定行。

    功能说明:
        - 逐行读取 UTF-8 文本；
        - 删除指定行号对应的内容；
        - 行号从 1 开始计数；
        - 删除后写回原文件并截断多余内容；
        - 行号无效或发生异常时返回 False。
        - 先写同目录临时文件，完成后替换原件；读取、转换或写入失败时保留原内容。

    Args:
        文件路径 (str): 要操作的文本文件路径。
        行号 (int): 要删除的行号，从 1 开始。

    Returns:
        bool:
            - True  : 删除成功。
            - False : 删除失败、行号无效或发生异常。

    Notes:
        适用文件：
            - 本函数按 UTF-8 普通文本方式读取或写入文件，不限制文件后缀。
            - 常见可处理后缀包括 .txt、.csv、.tsv、.log、.json、.jsonl、.md、.ini、.conf、.yaml、.xml，以及 .py、.js、.html、.css 等代码文本文件。
            - .docx、.xlsx、.pdf、图片、压缩包等非纯文本文件，不适合直接使用本函数处理。

        - 文件按 UTF-8 编码读取和写入；
        - 本函数会直接修改原文件。
    """
    try:
        位置 = index(行号)
        if 位置 < 1:
            return False
        找到 = False
        with 原子文本写入(文件路径, "utf-8") as 输出, open(文件路径, encoding="utf-8") as 输入:
            for 序号, 行 in enumerate(输入, start=1):
                if 序号 == 位置:
                    找到 = True
                else:
                    输出.write(行)
            if not 找到:
                raise IndexError("指定行号超出了文件范围")
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        print("===== 示例1：删除中间一行 =====")
        文件 = Path(临时目录) / "数据.txt"
        文件.write_text("第一行\n第二行\n第三行\n", encoding="utf-8")
        print("结果:", 删除指定行(str(文件), 2))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例2：删除第一行 =====")
        文件.write_text("A\nB\nC\n", encoding="utf-8")
        print("结果:", 删除指定行(str(文件), 1))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例3：删除最后一行 =====")
        文件.write_text("A\nB\nC\n", encoding="utf-8")
        print("结果:", 删除指定行(str(文件), 3))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例4：行号超出范围 =====")
        print("结果:", 删除指定行(str(文件), 99))

        print("\n===== 示例5：文件不存在 =====")
        不存在文件 = Path(临时目录) / "不存在.txt"
        print("结果:", 删除指定行(str(不存在文件), 1))

        print("\n===== 示例6：应用场景-删除已处理队列中的第一条任务 =====")
        文件 = Path(临时目录) / "任务队列.txt"
        文件.write_text("任务A\n任务B\n任务C\n", encoding="utf-8")
        print("结果:", 删除指定行(str(文件), 1))
        print("剩余任务:", 文件.read_text(encoding="utf-8"))
