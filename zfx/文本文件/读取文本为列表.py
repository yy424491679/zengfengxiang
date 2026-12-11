from typing import List


def 读取文本为列表(文件路径: str) -> List[str]:
    """读取文本文件，并把每一行内容整理成列表。

    功能说明:
        - 这个函数用于把文本文件读取成列表。
        - 文本文件中的每一行都会变成列表中的一个字符串成员。
        - 返回的每行内容会去掉行尾的换行符，但不会删除行内原有文字。
        - 常用于读取账号列表、链接列表、关键词列表、任务列表等一行一条的数据。

    Args:
        文件路径 (str): 要读取的文本文件路径。

    Returns:
        List[str]: 成功时返回文本行列表；失败时返回空列表 ``[]``。

    Notes:
        适用文件：
            - 本函数按 UTF-8 普通文本方式读取或写入文件，不限制文件后缀。
            - 常见可处理后缀包括 .txt、.csv、.tsv、.log、.json、.jsonl、.md、.ini、.conf、.yaml、.xml，以及 .py、.js、.html、.css 等代码文本文件。
            - .docx、.xlsx、.pdf、图片、压缩包等非纯文本文件，不适合直接使用本函数处理。
    """
    try:
        with open(文件路径, "r", encoding="utf-8") as 文件对象:
            return [行.rstrip("\n").rstrip("\r") for 行 in 文件对象]
    except Exception:
        return []


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        print("===== 示例1：读取普通文本为列表 =====")
        文件 = Path(临时目录) / "账号.txt"
        文件.write_text("user1\nuser2\nuser3\n", encoding="utf-8")
        print("结果:", 读取文本为列表(str(文件)))

        print("\n===== 示例2：读取空文件 =====")
        文件 = Path(临时目录) / "空文件.txt"
        文件.write_text("", encoding="utf-8")
        print("结果:", 读取文本为列表(str(文件)))

        print("\n===== 示例3：保留空行 =====")
        文件 = Path(临时目录) / "包含空行.txt"
        文件.write_text("第一行\n\n第三行\n", encoding="utf-8")
        print("结果:", 读取文本为列表(str(文件)))

        print("\n===== 示例4：读取不存在的文件 =====")
        文件 = Path(临时目录) / "不存在.txt"
        print("结果:", 读取文本为列表(str(文件)))

        print("\n===== 示例5：最后一行没有换行符 =====")
        文件 = Path(临时目录) / "无结尾换行.txt"
        文件.write_text("第一行\n第二行", encoding="utf-8")
        print("结果:", 读取文本为列表(str(文件)))

        print("\n===== 示例6：应用场景-读取任务队列 =====")
        文件 = Path(临时目录) / "任务队列.txt"
        文件.write_text("登录账号A\n发布文章B\n检查结果C\n", encoding="utf-8")
        任务列表 = 读取文本为列表(str(文件))
        print("任务数量:", len(任务列表))
        print("任务列表:", 任务列表)
