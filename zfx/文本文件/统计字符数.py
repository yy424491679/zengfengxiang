def 统计字符数(文件路径):
    """
    统计文本文件中的字符数量。

    功能说明:
        - 按 UTF-8 编码读取文本文件全部内容；
        - 使用 len() 统计字符串长度；
        - 读取失败或发生异常时返回 None。

    适用文件:
        - 本函数按 UTF-8 普通文本方式读取或写入文件，不限制文件后缀。
        - 常见可处理后缀包括 .txt、.csv、.tsv、.log、.json、.jsonl、.md、.ini、.conf、.yaml、.xml，以及 .py、.js、.html、.css 等代码文本文件。
        - .docx、.xlsx、.pdf、图片、压缩包等非纯文本文件，不适合直接使用本函数处理。
    参数
        文件路径 (str): 要统计字符数的文本文件路径。

    返回值
        int | None:
            - int  : 文件内容的字符数量，可能为 0。
            - None : 读取失败或发生异常。

    使用说明
        - 文件按 UTF-8 编码读取；
        - 换行符也会计入字符数。
    """
    try:
        # 以读取模式打开文件，并使用 UTF-8 编码
        with open(文件路径, 'r', encoding='utf-8') as file:
            内容 = file.read()
            return len(内容)  # 返回字符总数
    except Exception:
        return None


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        print("===== 示例1：统计普通文本字符数 =====")
        文件 = Path(临时目录) / "内容.txt"
        文件.write_text("abc", encoding="utf-8")
        print("结果:", 统计字符数(str(文件)))

        print("\n===== 示例2：中文字符统计 =====")
        文件.write_text("你好世界", encoding="utf-8")
        print("结果:", 统计字符数(str(文件)))

        print("\n===== 示例3：换行符也计入字符数 =====")
        文件.write_text("A\nB\n", encoding="utf-8")
        print("结果:", 统计字符数(str(文件)))

        print("\n===== 示例4：空文件 =====")
        文件.write_text("", encoding="utf-8")
        print("结果:", 统计字符数(str(文件)))

        print("\n===== 示例5：文件不存在 =====")
        不存在文件 = Path(临时目录) / "不存在.txt"
        print("结果:", 统计字符数(str(不存在文件)))

        print("\n===== 示例6：应用场景-检查文章字符数量 =====")
        文件 = Path(临时目录) / "文章.md"
        文件.write_text("标题\n这是一段正文。", encoding="utf-8")
        print("文章字符数:", 统计字符数(str(文件)))
