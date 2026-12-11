import hashlib


def SHA1哈希(字符串):
    """对文本的 UTF-8 字节计算 SHA1 摘要，返回小写十六进制文本，可用于对照两段内容。

    功能说明:
        对文本的 UTF-8 字节计算 SHA1 摘要，返回小写十六进制文本，可用于对照两段内容。

    Args:
        字符串 (str): 要进行哈希的字符串。

    Returns:
        str | None: 哈希值 (str)。失败则返回 None
    """
    try:
        哈希对象 = hashlib.sha1(字符串.encode('utf-8'))
        哈希值 = 哈希对象.hexdigest()
        return 哈希值
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(SHA1哈希("Hello"))

    print("示例2 · 中文和表情")
    print(SHA1哈希("中文🙂"))

    print("示例3 · 空文本")
    print(SHA1哈希(""))

    print("示例4 · 含有换行")
    print(SHA1哈希("A\nB"))

    print("示例5 · 缺失输入")
    print(SHA1哈希(None))

    print("示例6 · 应用场景：对比两次导出的清单，找出改过的字段")
    旧清单 = {"标题": "周报", "副标题": "第2期"}
    新清单 = {"标题": "周报", "副标题": "第3期"}
    已变更 = []
    for 字段, 新文本 in 新清单.items():
        if SHA1哈希(旧清单[字段]) != SHA1哈希(新文本):
            已变更.append(字段)
    print("有变化的字段", 已变更)
