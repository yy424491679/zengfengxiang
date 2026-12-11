import re


def 分割文本_按空白(待分割文本):
    """按空白字符把文本分割成列表。

    功能说明:
        - 空格、制表符、换行符等连续空白都会作为分隔位置。
        - 连续空白只产生一个分隔效果，不会产生空字符串元素。
        - 输入不是字符串或发生异常时返回 False。

    Args:
        待分割文本 (str): 要分割的原始文本。

    Returns:
        list[str] | Literal[False]: 成功时返回分割后的列表；失败时返回 False。

    Notes:
        - 全角空格和其他 Unicode 空白字符也会被识别；
        - 空字符串或只包含空白的文本会返回空列表。
    """
    try:
        if not isinstance(待分割文本, str):
            return False
        return re.findall(r"\S+", 待分割文本, flags=re.UNICODE)
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：按普通空格分割 =====")
    print("结果:", 分割文本_按空白("A B C"))

    print("\n===== 示例2：按连续空格分割 =====")
    print("结果:", 分割文本_按空白("A   B    C"))

    print("\n===== 示例3：按制表符分割 =====")
    print("结果:", 分割文本_按空白("A\tB\tC"))

    print("\n===== 示例4：按换行符分割 =====")
    print("结果:", 分割文本_按空白("第一行\n第二行\n第三行"))

    print("\n===== 示例5：包含首尾和混合空白 =====")
    print("结果:", 分割文本_按空白("  A\tB\nC  "))

    print("\n===== 示例6：空文本和参数异常 =====")
    print("空文本:", 分割文本_按空白(""))
    print("异常参数:", 分割文本_按空白(None))

    # 示例7：应用场景，读取不规则空格分隔的库存
    原始行 = ["苹果   3", "梨\t5"]
    库存 = {}
    for 行 in 原始行:
        商品, 数量 = 分割文本_按空白(行)
        库存[商品] = int(数量)
    print(库存)
