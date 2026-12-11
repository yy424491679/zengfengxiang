from typing import Optional


def 统计非空行数量(文件路径: str) -> Optional[int]:
    """统计文本文件中非空行的数量。

    功能说明:
        - 这个函数用于统计文本文件里有实际内容的行数。
        - 判断非空行时，会先对每行执行 ``strip()``，去掉空格、制表符和换行符后再判断。
        - 只有空格或只有换行符的行，会被视为空行。
        - 常用于统计账号数量、链接数量、关键词数量、有效任务数量等场景。

    Args:
        文件路径 (str): 要统计的文本文件路径。

    Returns:
        Optional[int]: 成功时返回非空行数量；失败时返回 ``None``。

    Notes:
        适用文件：
            - 本函数按 UTF-8 普通文本方式读取或写入文件，不限制文件后缀。
            - 常见可处理后缀包括 .txt、.csv、.tsv、.log、.json、.jsonl、.md、.ini、.conf、.yaml、.xml，以及 .py、.js、.html、.css 等代码文本文件。
            - .docx、.xlsx、.pdf、图片、压缩包等非纯文本文件，不适合直接使用本函数处理。
    """
    try:
        数量 = 0
        with open(文件路径, "r", encoding="utf-8") as 文件对象:
            for 行 in 文件对象:
                if 行.strip():
                    数量 += 1
        return 数量
    except Exception:
        return None


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        print("===== 示例1：统计普通文本非空行 =====")
        文件 = Path(临时目录) / "数据.txt"
        文件.write_text("a\nb\nc\n", encoding="utf-8")
        print("结果:", 统计非空行数量(str(文件)))

        print("\n===== 示例2：包含空行 =====")
        文件.write_text("a\n\nb\n\nc\n", encoding="utf-8")
        print("结果:", 统计非空行数量(str(文件)))

        print("\n===== 示例3：只有空格的行不计入 =====")
        文件.write_text("a\n   \n\t\nb\n", encoding="utf-8")
        print("结果:", 统计非空行数量(str(文件)))

        print("\n===== 示例4：空文件 =====")
        文件 = Path(临时目录) / "空文件.txt"
        文件.write_text("", encoding="utf-8")
        print("结果:", 统计非空行数量(str(文件)))

        print("\n===== 示例5：文件不存在 =====")
        文件 = Path(临时目录) / "不存在.txt"
        print("结果:", 统计非空行数量(str(文件)))

        print("\n===== 示例6：应用场景-统计有效账号数量 =====")
        文件 = Path(临时目录) / "账号.txt"
        文件.write_text("账号A\n\n账号B\n   \n账号C\n", encoding="utf-8")
        print("有效账号数量:", 统计非空行数量(str(文件)))
