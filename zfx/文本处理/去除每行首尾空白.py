def 去除每行首尾空白(文本):
    """去除多行文本中每一行开头和结尾的空白字符。"""
    try:
        if not isinstance(文本, str):
            return False
        return "\n".join(行.strip() for 行 in 文本.splitlines())
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：清理每行首尾空格 =====")
    print("结果:", 去除每行首尾空白("  第一行  \n  第二行  "))
    print("\n===== 示例2：清理每行制表符 =====")
    print("结果:", 去除每行首尾空白("\tA\t\n\tB\t"))
    print("\n===== 示例3：中间空白保持不变 =====")
    print("结果:", 去除每行首尾空白("  Hello World  "))
    print("\n===== 示例4：空行保持为空 =====")
    print("结果:", repr(去除每行首尾空白("A\n   \nB")))
    print("\n===== 示例5：处理单行文本 =====")
    print("结果:", 去除每行首尾空白("  单行文本  "))
    print("\n===== 示例6：参数异常 =====")
    print("结果:", 去除每行首尾空白(None))
