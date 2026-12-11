import json


def 提取所有字典(html文本):
    """从整段网页源码中依出现顺序提取 JSON 字典。

    参数
        html文本：网页源码，沿用 str() 转换输入的规则。正文和脚本都在搜索范围内。

    返回值
        每个成功解析的对象只收录一次，并保留其嵌套对象和数组。数组本身不会列入
        结果，其中的对象可以单独收录。没有有效对象或输入无法处理时返回空列表。

    示例
        >>> 提取所有字典('<p>{"外层":{"备注":"花括号 }"}}</p><script>let x = {};</script>')
        [{'外层': {'备注': '花括号 }'}}, {}]
    """
    try:
        文本 = str(html文本)
        解码器 = json.JSONDecoder()
        字典列表 = []
        起点 = 文本.find("{")
        while 起点 >= 0:
            try:
                字典, 终点 = 解码器.raw_decode(文本, 起点)
                字典列表.append(字典)
            except (ValueError, RecursionError):
                终点 = 起点 + 1
            起点 = 文本.find("{", 终点)
        return 字典列表
    except Exception:
        return []
