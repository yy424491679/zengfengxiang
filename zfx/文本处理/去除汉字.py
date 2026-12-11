def 去除汉字(文本):
    """删除文本中的常用汉字。

    功能说明:
        只删除匹配范围内的汉字，保留英文、数字和其他未命中的字符。

    Args:
        文本 (str): 传入要处理的字符串。

    Returns:
        str | Literal[False]: 返回处理后的文本。失败返回 False。
    """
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

    # 示例7：应用场景，从混合标签中分离货号
    标签 = ["红色A123", "蓝色B07"]
    货号 = [去除汉字(条目) for 条目 in 标签]
    print("待入库", 货号)
