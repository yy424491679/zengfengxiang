import json


def 提取所有字典(html文本):
    """从整段网页源码中依出现顺序提取 JSON 字典。

    功能说明:
        从整段网页源码中依出现顺序提取 JSON 字典。

    Args:
        html文本 (str): 网页源码，沿用 str() 转换输入的规则。正文和脚本都在搜索范围内。

    Returns:
        list[dict[str, object]]: 收集解析出来的 JSON 对象，保留嵌套结构；顶层数组本身不列入结果。没有可解析的对象时返回空列表。

    Examples:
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


if __name__ == "__main__":
    # 示例1：解析一条对象
    print(提取所有字典("{\"id\":7}"))

    # 示例2：保留嵌套字段
    print(提取所有字典("{\"place\":{\"city\":\"成都\"}}"))

    # 示例3：中间夹着无效括号
    print(提取所有字典("{bad} {\"ok\":true}"))

    # 示例4：没有对象
    print(提取所有字典("[3, 5]"))

    # 示例5：空内容
    print(提取所有字典(""))

    # 示例6：整理内容清单
    记录 = 提取所有字典('初始值 {"type":"draft"} 已发布 {"type":"post","id":17}')
    print([项["id"] for 项 in 记录 if 项.get("type") == "post"])
