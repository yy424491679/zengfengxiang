def 去除汉字(文本):
    """删除文本中的常用汉字。"""
    try:
        if not isinstance(文本, str):
            return False
        return "".join(字符 for 字符 in 文本 if not ("\u4e00" <= 字符 <= "\u9fff"))
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：删除普通汉字 =====")
    print("结果:", 去除汉字("Hello你好123!"))
    print("\n===== 示例2：保留英文和数字 =====")
    print("结果:", 去除汉字("自动化工具Pro2026"))
    print("\n===== 示例3：保留符号 =====")
    print("结果:", 去除汉字("你好，世界！"))
    print("\n===== 示例4：没有汉字 =====")
    print("结果:", 去除汉字("ABC123!"))
    print("\n===== 示例5：只包含汉字 =====")
    print("结果:", repr(去除汉字("你好世界")))
    print("\n===== 示例6：参数异常 =====")
    print("结果:", 去除汉字(None))
