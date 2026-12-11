import random
from typing import Optional


def 读取随机一行(文件路径: str) -> Optional[str]:
    """从文本文件中随机读取一行内容。

    功能说明:
        - 这个函数用于从文本文件的所有行中随机取出一行。
        - 返回结果会去掉行尾换行符，方便直接继续处理。
        - 如果文件为空、读取失败或发生异常，会返回 ``None``。
        - 常用于从账号池、链接池、关键词池、任务池中随机抽取一条数据。

    Args:
        文件路径 (str): 要读取的文本文件路径。

    Returns:
        Optional[str]: 成功时返回随机取出的一行文本；失败或文件为空时返回 ``None``。

    Notes:
        适用文件：
            - 本函数按 UTF-8 普通文本方式读取或写入文件，不限制文件后缀。
            - 常见可处理后缀包括 .txt、.csv、.tsv、.log、.json、.jsonl、.md、.ini、.conf、.yaml、.xml，以及 .py、.js、.html、.css 等代码文本文件。
            - .docx、.xlsx、.pdf、图片、压缩包等非纯文本文件，不适合直接使用本函数处理。
    """
    try:
        选中行 = None
        with open(文件路径, encoding="utf-8") as 文件:
            for 行数, 行 in enumerate(文件, start=1):
                # 第 n 行以 1/n 的概率取代之前的候选行，最终每行机会相等。
                if random.randrange(行数) == 0:
                    选中行 = 行.removesuffix("\n")
        return 选中行
    except Exception:
        return None


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        print("===== 示例1：从多行文本中随机取一行 =====")
        文件 = Path(临时目录) / "账号.txt"
        文件.write_text("账号A\n账号B\n账号C\n", encoding="utf-8")
        print("结果:", 读取随机一行(str(文件)))

        print("\n===== 示例2：只有一行时返回这一行 =====")
        文件 = Path(临时目录) / "单行.txt"
        文件.write_text("唯一账号\n", encoding="utf-8")
        print("结果:", 读取随机一行(str(文件)))

        print("\n===== 示例3：空文件 =====")
        文件 = Path(临时目录) / "空文件.txt"
        文件.write_text("", encoding="utf-8")
        print("结果:", 读取随机一行(str(文件)))

        print("\n===== 示例4：包含空行时空行也可能被取到 =====")
        文件 = Path(临时目录) / "包含空行.txt"
        文件.write_text("账号A\n\n账号B\n", encoding="utf-8")
        print("结果:", repr(读取随机一行(str(文件))))

        print("\n===== 示例5：文件不存在 =====")
        文件 = Path(临时目录) / "不存在.txt"
        print("结果:", 读取随机一行(str(文件)))

        print("\n===== 示例6：应用场景-从关键词池随机取一个关键词 =====")
        文件 = Path(临时目录) / "关键词.txt"
        文件.write_text("python\nmysql\nexcel\n自动化\n", encoding="utf-8")
        print("随机关键词:", 读取随机一行(str(文件)))
