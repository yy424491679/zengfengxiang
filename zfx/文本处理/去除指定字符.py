def 去除指定字符(文本, 指定字符):
    """删除文本中指定字符集合里的所有字符。

    功能说明:
        逐字符检查是否属于待删除集合，命中就移除，不受出现次数限制。

    Args:
        文本 (str): 要删除指定字符的原始文本。
        指定字符 (str): 要从原文中逐个剔除的字符。

    Returns:
        str | Literal[False]: 返回处理后的文本。失败返回 False。
    """
    try:
        if not isinstance(文本, str) or not isinstance(指定字符, str):
            return False
        return "".join(字符 for 字符 in 文本 if 字符 not in 指定字符)
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：删除多个指定字符 =====")
    print("结果:", 去除指定字符("A-B,C.D", ",-"))
    print("\n===== 示例2：删除标点字符 =====")
    print("结果:", 去除指定字符("你好，世界！", "，！"))
    print("\n===== 示例3：删除空格 =====")
    print("结果:", 去除指定字符("A B C", " "))
    print("\n===== 示例4：指定字符不存在 =====")
    print("结果:", 去除指定字符("ABC", "xyz"))
    print("\n===== 示例5：指定字符为空 =====")
    print("结果:", 去除指定字符("ABC", ""))
    print("\n===== 示例6：参数异常 =====")
    print("结果:", 去除指定字符(None, "-"))

    # 示例7：应用场景，统一订单号后比对
    订单号 = ["A-02 7", "A027", "B-12"]
    标准编号 = {去除指定字符(编号, "- ") for 编号 in 订单号}
    print(sorted(标准编号))
