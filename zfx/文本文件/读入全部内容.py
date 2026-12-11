def 读入全部内容(文件路径):
    """读取文本文件的全部内容。

    功能说明:
        - 按 UTF-8 编码读取指定文本文件；
        - 成功返回完整文件内容；
        - 读取失败或发生异常时返回 None。

    Args:
        文件路径 (str): 要读取的文本文件路径。

    Returns:
        str | None:
            - str  : 文件全部内容。
            - None : 读取失败或发生异常。

    Notes:
        适用文件：
            - 本函数按 UTF-8 普通文本方式读取或写入文件，不限制文件后缀。
            - 常见可处理后缀包括 .txt、.csv、.tsv、.log、.json、.jsonl、.md、.ini、.conf、.yaml、.xml，以及 .py、.js、.html、.css 等代码文本文件。
            - .docx、.xlsx、.pdf、图片、压缩包等非纯文本文件，不适合直接使用本函数处理。

        - 文件按 UTF-8 编码读取；
        - 空文件成功读取时返回空字符串 ""。
    """
    try:
        # 以读取模式打开文件，使用 UTF-8 编码
        with open(文件路径, 'r', encoding='utf-8') as file:
            文件内容 = file.read()
        return 文件内容
    except Exception:
        return None


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        print("===== 示例1：读取普通文本全部内容 =====")
        文件 = Path(临时目录) / "内容.txt"
        文件.write_text("第一行\n第二行\n", encoding="utf-8")
        print("结果:", 读入全部内容(str(文件)))

        print("\n===== 示例2：读取空文件 =====")
        文件.write_text("", encoding="utf-8")
        print("结果:", repr(读入全部内容(str(文件))))

        print("\n===== 示例3：读取 JSON 文本 =====")
        文件 = Path(临时目录) / "数据.json"
        文件.write_text('{"name": "zfx"}', encoding="utf-8")
        print("结果:", 读入全部内容(str(文件)))

        print("\n===== 示例4：读取多行日志 =====")
        文件 = Path(临时目录) / "日志.log"
        文件.write_text("启动\n运行\n结束\n", encoding="utf-8")
        print("结果:", 读入全部内容(str(文件)))

        print("\n===== 示例5：文件不存在 =====")
        不存在文件 = Path(临时目录) / "不存在.txt"
        print("结果:", 读入全部内容(str(不存在文件)))

        print("\n===== 示例6：应用场景-读取模板内容准备替换 =====")
        文件 = Path(临时目录) / "模板.txt"
        文件.write_text("你好，{用户名}，欢迎回来。", encoding="utf-8")
        模板 = 读入全部内容(str(文件))
        print("替换后:", 模板.replace("{用户名}", "小明"))
