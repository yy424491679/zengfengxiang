def 去除重复字符(文本):
    """删除文本中的重复字符，并保留每个字符第一次出现的顺序。

    功能说明:
        保留每个字符第一次出现的位置，后续再次出现时跳过。

    Args:
        文本 (str): 传入要处理的字符串。

    Returns:
        str | Literal[False]: 返回处理后的文本。失败返回 False。
    """
    try:
        if not isinstance(文本, str):
            return False
        已出现字符 = set()
        结果 = []
        for 字符 in 文本:
            if 字符 not in 已出现字符:
                已出现字符.add(字符)
                结果.append(字符)
        return "".join(结果)
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：删除重复英文字符 =====")
    print("结果:", 去除重复字符("abacad"))
    print("\n===== 示例2：删除重复数字字符 =====")
    print("结果:", 去除重复字符("1122334455"))
    print("\n===== 示例3：删除重复汉字 =====")
    print("结果:", 去除重复字符("你好你好世界"))
    print("\n===== 示例4：大小写字符分别保留 =====")
    print("结果:", 去除重复字符("AaAa"))
    print("\n===== 示例5：没有重复字符 =====")
    print("结果:", 去除重复字符("ABC123"))
    print("\n===== 示例6：参数异常 =====")
    print("结果:", 去除重复字符(None))

    # 示例7：应用场景，按出现顺序列出使用过的工位
    经过的工位 = "甲乙甲丙乙丁"
    首次经过 = 去除重复字符(经过的工位)
    print(" → ".join(首次经过))
