def 统一换行符(文本):
    """将文本中的换行符统一为 Unix 风格的换行符 ``\\n``。

    功能说明:
        - 把 Windows 换行符 ``\\r\\n`` 转换为 ``\\n``。
        - 把旧 Mac 换行符 ``\\r`` 转换为 ``\\n``。
        - 已经是 Unix 风格的 ``\\n`` 会保持不变。
        - 如果输入不是字符串，会先转换成字符串再处理。
        - 发生异常时返回空字符串。

    Args:
        文本 (str): 要处理的内容。

    Returns:
        str: 成功时返回统一换行符后的文本；失败时返回空字符串 ""。
    """
    try:
        if not isinstance(文本, str):
            文本 = str(文本)

        return 文本.replace("\r\n", "\n").replace("\r", "\n")
    except Exception:
        return ""


if __name__ == "__main__":
    print("===== 示例1：转换 Windows 换行符 =====")
    print("结果:", repr(统一换行符("A\r\nB\r\nC")))

    print("\n===== 示例2：转换旧 Mac 换行符 =====")
    print("结果:", repr(统一换行符("A\rB\rC")))

    print("\n===== 示例3：Unix 换行符保持不变 =====")
    print("结果:", repr(统一换行符("A\nB\nC")))

    print("\n===== 示例4：混合换行符 =====")
    print("结果:", repr(统一换行符("A\r\nB\rC\nD")))

    print("\n===== 示例5：没有换行符 =====")
    print("结果:", 统一换行符("ABC"))

    print("\n===== 示例6：非字符串会先转成字符串 =====")
    print("结果:", 统一换行符(12345))

    # 示例7：应用场景，合并不同平台导出的清单
    Windows清单 = "A01\r\nA02"
    旧格式清单 = "A03\rA04"
    编号 = 统一换行符(Windows清单 + "\n" + 旧格式清单).splitlines()
    print(编号)
