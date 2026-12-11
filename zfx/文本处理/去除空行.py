def 去除空行(文本):
    """删除多行文本中的所有空白行。

    功能说明:
        过滤掉清理两端空白后为空的整行。

    Args:
        文本 (str): 传入要处理的字符串。

    Returns:
        str | Literal[False]: 返回处理后的文本。失败返回 False。
    """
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

    # 示例7：应用场景，统计导入清单中的有效行
    文本 = "铅笔\n\n橡皮\n\n直尺"
    商品列表 = 去除空行(文本).splitlines()
    print("共", len(商品列表), "项：", 商品列表)
