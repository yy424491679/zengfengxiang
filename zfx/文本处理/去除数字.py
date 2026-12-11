def 去除数字(文本):
    """删除文本中的所有数字字符。

    功能说明:
        逐字符移除函数识别的数字，其他字符保持原有次序。

    Args:
        文本 (str): 传入要处理的字符串。

    Returns:
        str | Literal[False]: 返回处理后的文本。失败返回 False。
    """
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

    # 示例7：应用场景，按商品名称汇总不同编号
    商品记录 = ["铅笔01", "本子02", "铅笔03"]
    数量 = {}
    for 商品 in 商品记录:
        名称 = 去除数字(商品)
        数量[名称] = 数量.get(名称, 0) + 1
    print(数量)
