from typing import Optional


def 统计关键词所在行数量(文件路径: str, 关键词: str) -> Optional[int]:
    """统计文本文件中有多少行包含指定关键词。

    功能说明:
        - 这个函数用于统计包含某个关键词的行数。
        - 同一行里关键词出现多次，也只按 1 行计算。
        - 它和“取关键词出现次数”不同，本函数统计的是命中的行数量。
        - 常用于统计失败记录行数、成功记录行数、包含某状态的任务数量。

    Args:
        文件路径 (str): 要统计的文本文件路径。
        关键词 (str): 要查找的关键词。

    Returns:
        Optional[int]: 成功时返回包含关键词的行数量；失败时返回 ``None``。

    Notes:
        适用文件：
            - 本函数按 UTF-8 普通文本方式读取或写入文件，不限制文件后缀。
            - 常见可处理后缀包括 .txt、.csv、.tsv、.log、.json、.jsonl、.md、.ini、.conf、.yaml、.xml，以及 .py、.js、.html、.css 等代码文本文件。
            - .docx、.xlsx、.pdf、图片、压缩包等非纯文本文件，不适合直接使用本函数处理。
    """
    try:
        if not isinstance(关键词, str) or 关键词 == "":
            return None

        数量 = 0
        with open(文件路径, "r", encoding="utf-8") as 文件对象:
            for 行 in 文件对象:
                if 关键词 in 行:
                    数量 += 1
        return 数量
    except Exception:
        return None


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        print("===== 示例1：统计包含成功的行数 =====")
        文件 = Path(临时目录) / "状态.txt"
        文件.write_text("任务1 成功\n任务2 失败\n任务3 成功\n", encoding="utf-8")
        print("结果:", 统计关键词所在行数量(str(文件), "成功"))

        print("\n===== 示例2：关键词不存在 =====")
        print("结果:", 统计关键词所在行数量(str(文件), "等待"))

        print("\n===== 示例3：同一行出现多次只算一行 =====")
        文件.write_text("成功 成功 成功\n失败\n成功\n", encoding="utf-8")
        print("结果:", 统计关键词所在行数量(str(文件), "成功"))

        print("\n===== 示例4：空关键词 =====")
        print("结果:", 统计关键词所在行数量(str(文件), ""))

        print("\n===== 示例5：文件不存在 =====")
        文件 = Path(临时目录) / "不存在.txt"
        print("结果:", 统计关键词所在行数量(str(文件), "成功"))

        print("\n===== 示例6：应用场景-统计失败任务数量 =====")
        文件 = Path(临时目录) / "运行日志.txt"
        文件.write_text("账号A 成功\n账号B 失败\n账号C 失败\n账号D 成功\n", encoding="utf-8")
        print("失败任务数量:", 统计关键词所在行数量(str(文件), "失败"))
