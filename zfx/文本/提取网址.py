import re
from urllib.parse import urlsplit


def 提取网址(文本: str, *, 去重: bool = False) -> list[str]:
    """从消息或笔记中提取以 http:// 或 https:// 开头的网址，按原文的出现顺序返回。

    功能说明:
        在空白、引号和常见中文标点处结束，去掉末尾的句号、逗号及多余的右括号。
        网址须带主机名，允许端口、参数、片段和 IPv6 地址。相邻中文正文宜使用空格或标点隔开。
        返回值用于整理文本，函数不会访问链接。去重按完整字符串精确比较。

    Args:
        文本 (str): 需要处理的原始字符串。
        去重 (bool): 是否只保留相同内容的第一次出现。

    Returns:
        list[str]: 按出现顺序提取的网址；无匹配时为空列表。

    Raises:
        TypeError: 文本须为字符串，去重须为布尔值。
    """
    if not isinstance(文本, str) or not isinstance(去重, bool):
        raise TypeError("文本须为字符串，去重须为布尔值")
    找到 = []
    for 命中 in re.finditer(r"""(?<![a-zA-Z0-9+.-])https?://[^\s<>"'，。；、！？：“”‘’（）【】]+""", 文本, re.IGNORECASE):
        地址 = 命中.group()
        # 例如正文中的 (https://example.org/a(b)) 应保留路径内成对的括号。
        多余 = {右: 地址.count(右) - 地址.count(左) for 左, 右 in ("()", "[]", "{}")}
        末端 = len(地址)
        while 末端:
            字符 = 地址[末端 - 1]
            if 字符 in ".,;!":
                末端 -= 1
            elif 多余.get(字符, 0) > 0:
                多余[字符] -= 1
                末端 -= 1
            else:
                break
        地址 = 地址[:末端]
        try:
            各段 = urlsplit(地址)
            if not 各段.hostname:
                continue
            _ = 各段.port  # 验证端口格式及范围。
        except ValueError:
            continue
        找到.append(地址)
    return list(dict.fromkeys(找到)) if 去重 else 找到


if __name__ == "__main__":
    # 示例1：普通网页链接
    print(提取网址("参考 https://example.org/docs。"))
    # 示例2：保留参数和片段
    print(提取网址("链接 https://example.org/a?page=2#top"))
    # 示例3：保留路径中的成对括号
    print(提取网址("(https://example.org/a(b))"))
    # 示例4：不含网络地址
    print(提取网址("今天还没有提交链接"))
    # 示例5：输入类型错误
    try:
        提取网址(12)
    except TypeError as 错误:
        print(错误)
    # 示例6：从两天的值班记录里取出首次出现的文档地址
    记录 = "周一 https://example.org/a、https://example.org/b\n周二 https://example.org/a"
    for 序号, 地址 in enumerate(提取网址(记录, 去重=True), start=1):
        print(序号, 地址)
