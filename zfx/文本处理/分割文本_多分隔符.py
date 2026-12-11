import re


def 分割文本_多分隔符(待分割文本, 分隔符列表):
    """按多个分隔符把文本分割成列表。

    功能说明:
        - 这个函数用于按照多个指定分隔符拆分文本。
        - 分隔符可以是逗号、分号、竖线等单个字符，也可以是多个字符组成的字符串。
        - 分隔符列表中的任意一个分隔符匹配到时，都会进行分割。
        - 输入类型非法或分隔符列表为空时返回 False。

    Args:
        待分割文本 (str): 要分割的原始文本。
        分隔符列表 (list[str] | tuple[str, ...]): 要使用的多个分隔符。

    Returns:
        list[str] | Literal[False]: 成功时返回分割后的列表；失败时返回 False。

    Notes:
        - 分隔符会按普通字符串处理，不支持正则表达式语法；
        - 返回结果保留空字段，与 Python split() 的基本行为一致；
        - 多个分隔符连续出现时，可能产生空字符串元素。
    """
    try:
        if not isinstance(待分割文本, str):
            return False
        if not isinstance(分隔符列表, (list, tuple)) or not 分隔符列表:
            return False
        if not all(isinstance(分隔符, str) and 分隔符 for 分隔符 in 分隔符列表):
            return False

        # 先匹配较长的分隔符，避免多字符分隔符被短分隔符提前截断。
        排序后的分隔符 = sorted(set(分隔符列表), key=len, reverse=True)
        分隔符模式 = "|".join(re.escape(分隔符) for 分隔符 in 排序后的分隔符)
        return re.split(分隔符模式, 待分割文本)
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：按多个单字符分隔符分割 =====")
    print("结果:", 分割文本_多分隔符("苹果,香蕉；橙子|西瓜", [",", "；", "|"]))

    print("\n===== 示例2：按多个多字符分隔符分割 =====")
    print("结果:", 分割文本_多分隔符("账号----密码====令牌", ["----", "===="]))

    print("\n===== 示例3：分隔符不存在 =====")
    print("结果:", 分割文本_多分隔符("abcdef", [",", "；"]))

    print("\n===== 示例4：连续分隔符会保留空字段 =====")
    print("结果:", 分割文本_多分隔符("A,,B||C", [",", "||"]))

    print("\n===== 示例5：分隔符列表为空 =====")
    print("结果:", 分割文本_多分隔符("A-B-C", []))

    print("\n===== 示例6：应用场景-拆分混合格式资料 =====")
    资料 = "user1----pass1；token1|备注"
    print("字段:", 分割文本_多分隔符(资料, ["----", "；", "|"]))
