from collections.abc import Iterable


def 拼接文本(各项: Iterable[str], 连接符: str = "", *, 跳过空项: bool = False) -> str:
    """把一组字符串按顺序连接成一个字符串，支持列表、元组和生成器。

    功能说明:
        连接符只放在相邻两项之间。
        默认保留空串；跳过空项=True 会略过空串，空格仍会保留。没有项目时返回空字符串。
        各项必须是多个字符串组成的可迭代对象；单独传一个字符串或混入非字符串会抛出 TypeError。

    Args:
        各项 (Iterable[str]): 按需要的顺序提供字符串，例如列表或生成器。
        连接符 (str): 插入相邻两项之间的文字，空字符串表示直接连接。
        跳过空项 (bool): 是否跳过空字符串；仅由空格组成的项仍然保留。

    Returns:
        str: 由各项依次连接成的字符串；空输入返回空字符串。

    Raises:
        TypeError: 各项应为字符串序列，连接符应为字符串；跳过空项必须是布尔值。
    """
    if isinstance(各项, (str, bytes)) or not isinstance(连接符, str):
        raise TypeError("各项应为字符串序列，连接符应为字符串")
    if type(跳过空项) is not bool:
        raise TypeError("跳过空项必须是布尔值")
    if 跳过空项:
        return 连接符.join(项 for 项 in 各项 if 项 != "")
    return 连接符.join(各项)


if __name__ == "__main__":
    # 示例1：拼接中文词语
    print(拼接文本(["江", "河", "湖", "海"]))

    # 示例2：添加分隔符
    print(拼接文本(["上", "中", "下"], "/"))

    # 示例3：跳过空字段
    print(拼接文本(["甲", "", "乙"], "、", 跳过空项=True))

    # 示例4：没有内容
    print(repr(拼接文本([])))

    # 示例5：发现错误值
    try:
        拼接文本(["甲", 2])
    except TypeError as 错误:
        print(错误)

    # 示例6：把生成的订单行拼成一张清单
    行 = (f"{号}：{数量} 本" for 号, 数量 in [("A", 2), ("B", 5)])
    print(拼接文本(行, "\n"))
