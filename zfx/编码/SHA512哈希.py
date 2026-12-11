import hashlib


def SHA512哈希(字符串):
    """对文本的 UTF-8 字节计算 SHA512 摘要，返回小写十六进制文本，可用于对照两段内容。

    功能说明:
        对文本的 UTF-8 字节计算 SHA512 摘要，返回小写十六进制文本，可用于对照两段内容。

    Args:
        字符串 (str): 要进行哈希的字符串。

    Returns:
        str | None: 哈希值 (str)。失败则返回 None
    """
    try:
        哈希对象 = hashlib.sha512(字符串.encode('utf-8'))
        哈希值 = 哈希对象.hexdigest()
        return 哈希值
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(SHA512哈希("Hello"))

    print("示例2 · 中文和表情")
    print(SHA512哈希("中文🙂"))

    print("示例3 · 空文本")
    print(SHA512哈希(""))

    print("示例4 · 含有换行")
    print(SHA512哈希("A\nB"))

    print("示例5 · 缺失输入")
    print(SHA512哈希(None))

    print("示例6 · 应用场景：生成文档的内容摘要清单")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "摘要", SHA512哈希(原文))
