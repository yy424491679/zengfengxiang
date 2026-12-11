def 去除数字(文本):
    """删除文本中的所有数字字符。"""
    try:
        if not isinstance(文本, str):
            return False
        return "".join(字符 for 字符 in 文本 if not 字符.isdigit())
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：删除普通数字 =====")
    print("结果:", 去除数字("订单A20260802"))
    print("\n===== 示例2：删除混合文本中的数字 =====")
    print("结果:", 去除数字("abc123你好456"))
    print("\n===== 示例3：没有数字 =====")
    print("结果:", 去除数字("ABC你好"))
    print("\n===== 示例4：只包含数字 =====")
    print("结果:", repr(去除数字("123456")))
    print("\n===== 示例5：数字和符号混合 =====")
    print("结果:", 去除数字("订单号：2026-0802"))
    print("\n===== 示例6：参数异常 =====")
    print("结果:", 去除数字(None))
