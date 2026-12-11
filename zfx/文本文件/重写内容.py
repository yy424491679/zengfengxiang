from pathlib import Path

if not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from zfx.文件._原子文本 import 原子文本写入


def 重写内容(文件路径, 内容):
    """重写文本文件的全部内容。

    功能说明:
        - 以写入模式打开指定文本文件；
        - 使用 内容 覆盖原文件全部内容；
        - 按 UTF-8 编码写入；
        - 写入成功返回 True，失败返回 False。
        - 先写同目录临时文件，完成后替换原件；读取、转换或写入失败时保留原内容。

    Args:
        文件路径 (str): 要重写的文本文件路径。
        内容 (str): 要写入的新文本内容。

    Returns:
        bool:
            - True  : 重写成功。
            - False : 写入失败或发生异常。

    Notes:
        适用文件：
            - 本函数按 UTF-8 普通文本方式读取或写入文件，不限制文件后缀。
            - 常见可处理后缀包括 .txt、.csv、.tsv、.log、.json、.jsonl、.md、.ini、.conf、.yaml、.xml，以及 .py、.js、.html、.css 等代码文本文件。
            - .docx、.xlsx、.pdf、图片、压缩包等非纯文本文件，不适合直接使用本函数处理。

        - 文件按 UTF-8 编码写入；
        - 本函数会覆盖原文件内容。
    """
    try:
        # 以写入模式打开文件，并使用 UTF-8 编码
        with 原子文本写入(文件路径, "utf-8") as file:
            # 将新内容写入文件
            file.write(内容)

        return True
    except Exception:
        return False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        print("===== 示例1：重写普通文本内容 =====")
        文件 = Path(临时目录) / "内容.txt"
        文件.write_text("旧内容", encoding="utf-8")
        print("结果:", 重写内容(str(文件), "新内容"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例2：写入多行内容 =====")
        print("结果:", 重写内容(str(文件), "第一行\n第二行\n"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例3：写入空字符串等于清空文件 =====")
        print("结果:", 重写内容(str(文件), ""))
        print("文件内容:", repr(文件.read_text(encoding="utf-8")))

        print("\n===== 示例4：文件不存在时自动创建 =====")
        文件 = Path(临时目录) / "新文件.txt"
        print("结果:", 重写内容(str(文件), "创建并写入"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例5：无效目录路径 =====")
        文件 = Path(临时目录) / "不存在目录" / "文件.txt"
        print("结果:", 重写内容(str(文件), "内容"))

        print("\n===== 示例6：应用场景-重新生成任务清单 =====")
        文件 = Path(临时目录) / "任务清单.txt"
        新任务 = "登录\n采集\n保存\n"
        print("结果:", 重写内容(str(文件), 新任务))
        print("任务清单:", 文件.read_text(encoding="utf-8"))
