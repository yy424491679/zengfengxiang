def 去除制表符(文本):
    """删除文本中的所有制表符。"""
    try:
        if not isinstance(文本, str):
            return False
        return 文本.replace("\t", "")
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：删除中间制表符 =====")
    print("结果:", 去除制表符("A\tB\tC"))
    print("\n===== 示例2：删除开头制表符 =====")
    print("结果:", repr(去除制表符("\tABC")))
    print("\n===== 示例3：删除结尾制表符 =====")
    print("结果:", repr(去除制表符("ABC\t")))
    print("\n===== 示例4：没有制表符 =====")
    print("结果:", 去除制表符("ABC"))
    print("\n===== 示例5：换行符不会被删除 =====")
    print("结果:", repr(去除制表符("A\tB\nC")))
    print("\n===== 示例6：参数异常 =====")
    print("结果:", 去除制表符(None))
