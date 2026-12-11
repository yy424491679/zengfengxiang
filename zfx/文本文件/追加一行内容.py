from pathlib import Path


def 追加一行内容(文件路径: str, 内容: str) -> bool:
    r"""向文本文件末尾追加一行内容。

    功能说明:
        - 这个函数用于把一条内容追加到文本文件末尾。
        - 函数会自动在内容后面补充换行符，不需要调用方自己写 ``\n``。
        - 如果文件不存在，会自动创建文件。
        - 常用于记录日志、保存新账号、追加新链接、追加新任务等场景。

    Args:
        文件路径 (str): 要追加内容的文本文件路径。
        内容 (str): 要追加的一行文本内容。

    Returns:
        bool: 追加成功返回 ``True``；失败时返回 ``False``。

    Notes:
        适用文件：
            - 本函数按 UTF-8 普通文本方式读取或写入文件，不限制文件后缀。
            - 常见可处理后缀包括 .txt、.csv、.tsv、.log、.json、.jsonl、.md、.ini、.conf、.yaml、.xml，以及 .py、.js、.html、.css 等代码文本文件。
            - .docx、.xlsx、.pdf、图片、压缩包等非纯文本文件，不适合直接使用本函数处理。
    """
    try:
        if not isinstance(内容, str):
            return False

        输出路径 = Path(文件路径)
        if not str(输出路径).strip():
            return False
        if 输出路径.parent != Path("."):
            输出路径.parent.mkdir(parents=True, exist_ok=True)

        with open(输出路径, "a", encoding="utf-8") as 文件对象:
            文件对象.write(内容)
            文件对象.write("\n")

        return True
    except Exception:
        return False


if __name__ == "__main__":
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        print("===== 示例1：追加普通一行 =====")
        文件 = Path(临时目录) / "日志.txt"
        print("结果:", 追加一行内容(str(文件), "任务1完成"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例2：连续追加多行 =====")
        print("结果:", 追加一行内容(str(文件), "任务2完成"))
        print("结果:", 追加一行内容(str(文件), "任务3完成"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例3：追加空字符串 =====")
        文件 = Path(临时目录) / "空行.txt"
        print("结果:", 追加一行内容(str(文件), ""))
        print("文件内容:", repr(文件.read_text(encoding="utf-8")))

        print("\n===== 示例4：内容不是字符串 =====")
        文件 = Path(临时目录) / "错误.txt"
        print("结果:", 追加一行内容(str(文件), 123))

        print("\n===== 示例5：自动创建上级目录 =====")
        文件 = Path(临时目录) / "结果" / "输出.txt"
        print("结果:", 追加一行内容(str(文件), "自动创建目录"))
        print("文件内容:", 文件.read_text(encoding="utf-8"))

        print("\n===== 示例6：应用场景-记录运行结果 =====")
        文件 = Path(临时目录) / "运行结果.txt"
        for 任务名 in ["登录", "采集", "保存"]:
            追加一行内容(str(文件), f"{任务名}----成功")
        print("文件内容:", 文件.read_text(encoding="utf-8"))
