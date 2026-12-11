import os


def 读运行目录文件(文件名称):
    """读取当前运行目录下指定文件的全部内容。

    功能说明:
        - 使用 os.getcwd() 获取当前运行目录；
        - 将运行目录与 文件名称 拼接成完整路径；
        - 按 UTF-8 编码读取文件全部内容；
        - 读取失败或发生异常时返回 None。

    Args:
        文件名称 (str): 当前运行目录下要读取的文本文件名称。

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
        - 本函数接收文件名，不需要传入完整路径。
    """
    try:
        # 获取运行目录下的完整文件路径
        文件路径 = os.path.join(os.getcwd(), 文件名称)

        # 以读取模式打开文件，使用 UTF-8 编码
        with open(文件路径, 'r', encoding='utf-8') as 文件:
            内容 = 文件.read()
        return 内容
    except Exception:
        return None


if __name__ == "__main__":
    import os
    from pathlib import Path
    from tempfile import TemporaryDirectory

    原运行目录 = os.getcwd()
    with TemporaryDirectory() as 临时目录:
        try:
            os.chdir(临时目录)

            print("===== 示例1：读取运行目录下的文件 =====")
            Path("配置.txt").write_text("debug=true", encoding="utf-8")
            print("结果:", 读运行目录文件("配置.txt"))

            print("\n===== 示例2：读取空文件 =====")
            Path("空文件.txt").write_text("", encoding="utf-8")
            print("结果:", repr(读运行目录文件("空文件.txt")))

            print("\n===== 示例3：读取日志文件 =====")
            Path("运行.log").write_text("启动\n完成\n", encoding="utf-8")
            print("结果:", 读运行目录文件("运行.log"))

            print("\n===== 示例4：文件不存在 =====")
            print("结果:", 读运行目录文件("不存在.txt"))

            print("\n===== 示例5：读取运行目录下子目录中的文件 =====")
            Path("子目录").mkdir()
            Path("子目录/数据.txt").write_text("内容", encoding="utf-8")
            print("结果:", 读运行目录文件("子目录/数据.txt"))

            print("\n===== 示例6：应用场景-读取运行目录配置 =====")
            Path("app.conf").write_text("host=127.0.0.1\nport=3306\n", encoding="utf-8")
            print("配置内容:", 读运行目录文件("app.conf"))
        finally:
            os.chdir(原运行目录)
