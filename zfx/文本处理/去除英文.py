def 去除英文(文本):
    """删除文本中的英文字母，保留数字、汉字和符号。"""
    try:
        if not isinstance(文本, str):
            return False
        return "".join(字符 for 字符 in 文本 if not ("a" <= 字符 <= "z" or "A" <= 字符 <= "Z"))
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：删除大小写英文 =====")
    print("结果:", 去除英文("Hello WORLD"))
    print("\n===== 示例2：保留中文和数字 =====")
    print("结果:", 去除英文("Hello你好123"))
    print("\n===== 示例3：保留符号 =====")
    print("结果:", 去除英文("ABC-123!"))
    print("\n===== 示例4：没有英文 =====")
    print("结果:", 去除英文("你好123!"))
    print("\n===== 示例5：只包含英文 =====")
    print("结果:", repr(去除英文("ABCxyz")))
    print("\n===== 示例6：参数异常 =====")
    print("结果:", 去除英文(None))
