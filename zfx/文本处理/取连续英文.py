import re


def 取连续英文(文本):
    """取出文本中所有连续的英文字母片段。

    功能说明:
        - 从混合文本中提取连续出现的英文字母内容。
        - 汉字、数字、符号和空白会作为分隔位置。
        - 多个英文片段会分别保存并以列表返回。
        - 找不到英文或发生异常时返回空列表。

    Args:
        文本 (str): 要提取英文片段的原始文本。

    Returns:
        list[str]: 成功时返回英文片段列表；没有匹配内容或失败时返回空列表。

    Notes:
        - 当前识别英文字母 A-Z 和 a-z；
        - 连字符、下划线和数字不会包含在英文片段中。
    """
    try:
        if not isinstance(文本, str):
            return []
        return re.findall(r"[A-Za-z]+", 文本)
    except Exception:
        return []


if __name__ == "__main__":
    print("===== 示例1：提取多个英文片段 =====")
    print("结果:", 取连续英文("Hello你好World123"))
    print("\n===== 示例2：提取英文单词 =====")
    print("结果:", 取连续英文("This is a Python tool"))
    print("\n===== 示例3：英文之间有数字 =====")
    print("结果:", 取连续英文("abc123def456"))
    print("\n===== 示例4：英文之间有符号 =====")
    print("结果:", 取连续英文("user-name@example.com"))
    print("\n===== 示例5：只包含汉字和数字 =====")
    print("结果:", 取连续英文("自动化工具2026"))
    print("\n===== 示例6：空文本和参数异常 =====")
    print("空文本:", 取连续英文(""))
    print("异常参数:", 取连续英文(None))

    # 示例7：应用场景，识别设备日志中的级别
    日志 = ["INFO:任务完成", "WARN:库存不足", "编号123"]
    for 行 in 日志:
        单词 = 取连续英文(行)
        print(单词[0] if 单词 else "未知级别")
