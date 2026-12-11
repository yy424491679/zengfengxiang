def 去除重复行(文本):
    """删除多行文本中的重复行，并保留第一次出现的顺序。"""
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
