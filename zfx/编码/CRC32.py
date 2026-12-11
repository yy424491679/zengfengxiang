import zlib


def CRC32(字符串):
    """计算输入文本的 UTF-8 字节所对应的 CRC32 整数校验值，可用于快速核对数据。

    功能说明:
        计算输入文本的 UTF-8 字节所对应的 CRC32 整数校验值，可用于快速核对数据。

    Args:
        字符串 (str): 要计算校验和的字符串。

    Returns:
        int | None: CRC32 校验和 (int)。
    """
    try:
        return zlib.crc32(字符串.encode('utf-8'))
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 英文文本")
    print(CRC32("Hello"))

    print("示例2 · 中文和表情")
    print(CRC32("中文🙂"))

    print("示例3 · 空文本")
    print(CRC32(""))

    print("示例4 · 含有换行")
    print(CRC32("A\nB"))

    print("示例5 · 缺失输入")
    print(CRC32(None))

    print("示例6 · 应用场景：生成配置项内容校验清单")
    标签记录 = {"标题": "周报", "副标题": "第2期"}
    for 字段, 原文 in 标签记录.items():
        print(字段, "原文", 原文, "校验值", CRC32(原文))
