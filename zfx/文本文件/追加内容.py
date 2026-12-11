def 追加内容(文件路径, 内容):
    """向文本文件末尾追加内容。

    功能说明:
        - 以追加模式打开指定文本文件；
        - 按 UTF-8 编码写入 内容；
        - 写入成功返回 True；
        - 写入失败或发生异常时返回 False。

    Args:
        文件路径 (str): 要追加内容的文本文件路径。
        内容 (str): 要追加写入的文本内容。

    Returns:
        bool:
            - True  : 追加写入成功。
            - False : 写入失败或发生异常。

    Notes:
        适用文件：
            - 本函数按 UTF-8 普通文本方式读取或写入文件，不限制文件后缀。
            - 常见可处理后缀包括 .txt、.csv、.tsv、.log、.json、.jsonl、.md、.ini、.conf、.yaml、.xml，以及 .py、.js、.html、.css 等代码文本文件。
            - .docx、.xlsx、.pdf、图片、压缩包等非纯文本文件，不适合直接使用本函数处理。

        - 文件按 UTF-8 编码写入；
        - 函数不会自动补充换行符，需要调用方自行决定。
    """
    try:
        # 以追加模式打开文件，使用 UTF-8 编码
        with open(文件路径, 'a', encoding='utf-8') as 文件:
            文件.write(内容)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        print("===== 示例1：追加普通内容 =====")
        文件 = Path(临时目录) / "日志.txt"
        文件.write_text("原内容\n", encoding="utf-8")
        print("结果:", 追加内容(str(文件), "追加内容\n"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例2：追加内容不自动换行 =====")
        文件.write_text("A", encoding="utf-8")
        print("结果:", 追加内容(str(文件), "B"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例3：向不存在文件追加会创建文件 =====")
        文件 = Path(临时目录) / "新文件.txt"
        print("结果:", 追加内容(str(文件), "第一段"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例4：追加空字符串 =====")
        print("结果:", 追加内容(str(文件), ""))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例5：无效目录路径 =====")
        文件 = Path(临时目录) / "不存在目录" / "文件.txt"
        print("结果:", 追加内容(str(文件), "内容"))

        print("\n===== 示例6：应用场景-追加运行日志片段 =====")
        文件 = Path(临时目录) / "运行.log"
        追加内容(str(文件), "启动\n")
        追加内容(str(文件), "采集完成\n")
        追加内容(str(文件), "保存完成\n")
        print("日志内容:", 文件.read_text(encoding="utf-8"))
