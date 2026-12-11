def 去除空行(文本):
    """删除多行文本中的所有空白行。"""
    try:
        if not isinstance(文本, str):
            return False
        return "\n".join(行 for 行 in 文本.splitlines() if 行.strip())
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：删除普通空行 =====")
    print("结果:", 去除空行("第一行\n\n第二行\n第三行"))
    print("\n===== 示例2：删除只包含空格的行 =====")
    print("结果:", 去除空行("A\n   \nB"))
    print("\n===== 示例3：删除只包含制表符的行 =====")
    print("结果:", 去除空行("A\n\t\nB"))
    print("\n===== 示例4：没有空行 =====")
    print("结果:", 去除空行("A\nB\nC"))
    print("\n===== 示例5：空文本 =====")
    print("结果:", repr(去除空行("")))
    print("\n===== 示例6：参数异常 =====")
    print("结果:", 去除空行(None))
