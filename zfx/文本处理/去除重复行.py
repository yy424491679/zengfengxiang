def 去除重复行(文本):
    """删除多行文本中的重复行，并保留第一次出现的顺序。

    功能说明:
        按整行精确比较，只留下各行第一次出现的内容。

    Args:
        文本 (str): 传入要处理的字符串。

    Returns:
        str | Literal[False]: 返回处理后的文本。失败返回 False。
    """
    try:
        if not isinstance(文本, str):
            return False
        已出现行 = set()
        结果 = []
        for 行 in 文本.splitlines():
            if 行 not in 已出现行:
                已出现行.add(行)
                结果.append(行)
        return "\n".join(结果)
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：删除重复行 =====")
    print("结果:", 去除重复行("A\nB\nA\nC\nB"))
    print("\n===== 示例2：重复行不连续 =====")
    print("结果:", 去除重复行("第一行\n第二行\n第三行\n第一行"))
    print("\n===== 示例3：完全没有重复行 =====")
    print("结果:", 去除重复行("A\nB\nC"))
    print("\n===== 示例4：空行也会参与去重 =====")
    print("结果:", repr(去除重复行("A\n\nB\n\nC")))
    print("\n===== 示例5：空文本 =====")
    print("结果:", repr(去除重复行("")))
    print("\n===== 示例6：参数异常 =====")
    print("结果:", 去除重复行(None))

    # 示例7：应用场景，合并两批待发货编号
    上午 = ["A01", "A02"]
    下午 = ["A02", "A03"]
    待发货 = 去除重复行("\n".join(上午 + 下午)).splitlines()
    print(待发货)
