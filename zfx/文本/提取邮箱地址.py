import re


def 提取邮箱地址(文本: str, *, 去重: bool = False) -> list[str]:
    """从普通文本中找出常见的 ASCII 邮箱地址，保留原来的大小写与出现顺序。

    功能说明:
        支持带点、加号和下划线等常用写法，域名至少含一个点。可按完全相同的拼写去重。
        引号本地部分和国际化邮箱不在此入口的匹配范围。提取结果不能证明邮箱可以收信。

    Args:
        文本 (str): 需要处理的原始字符串。
        去重 (bool): 是否只保留相同内容的第一次出现。

    Returns:
        list[str]: 保留原有拼写的邮箱地址列表；无匹配时为空列表。

    Raises:
        TypeError: 文本须为字符串，去重须为布尔值。
    """
    if not isinstance(文本, str) or not isinstance(去重, bool):
        raise TypeError("文本须为字符串，去重须为布尔值")
    名段 = r"[A-Za-z0-9_%+-]+"
    域段 = r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
    规则 = rf"(?<![A-Za-z0-9._%+@-]){名段}(?:\.{名段})*@{域段}(?:\.{域段})+(?![A-Za-z0-9_@-]|\.[A-Za-z0-9_])"
    匹配 = re.findall(规则, 文本)
    return list(dict.fromkeys(匹配)) if 去重 else 匹配


if __name__ == "__main__":
    # 示例1：中文正文里的地址
    print(提取邮箱地址("请寄到 a@example.org。"))
    # 示例2：加号标签和子域名
    print(提取邮箱地址("user+news@mail.example.org"))
    # 示例3：重复地址只保留第一次
    print(提取邮箱地址("a@example.org, a@example.org", 去重=True))
    # 示例4：缺少域名后缀
    print(提取邮箱地址("用户@，无地址。"))
    # 示例5：输入类型错误
    try:
        提取邮箱地址(None)
    except TypeError as 错误:
        print(错误)
    # 示例6：从两段来信中整理抄送名单
    来信 = ["责编 editor@example.org", "抄送 editor@example.org, sales@example.org"]
    地址 = 提取邮箱地址("\n".join(来信), 去重=True)
    print("共", len(地址), "项", "; ".join(地址))
