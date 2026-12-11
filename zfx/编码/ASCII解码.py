def ASCII解码(编码列表):
    """把整数编号依次还原成字符并连成文本，如 [65, 66] 会得到 AB。

    功能说明:
        把整数编号依次还原成字符并连成文本，如 [65, 66] 会得到 AB。

    Args:
        编码列表 (list[int]): 由整数组成的字符码位列表。

    Returns:
        str | None: 解码后的字符串 (str)。失败则返回 None
    """
    try:
        解码后的字符串 = ''.join(chr(num) for num in 编码列表)
        return 解码后的字符串
    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 英文码位")
    print(ASCII解码([65, 66]))

    print("示例2 · 中文码位")
    print(ASCII解码([20013, 25991]))

    print("示例3 · 空列表")
    print(ASCII解码([]))

    print("示例4 · 表情码位")
    print(ASCII解码([0x1F642]))

    print("示例5 · 越界码位")
    print(ASCII解码([-1]))

    print("示例6 · 应用场景：批量还原文本并标注无效数据")
    待解析 = [[21551, 21160], [20572, 27490]]
    for 序号, 数据 in enumerate(待解析, start=1):
        结果 = ASCII解码(数据)
        print(序号, "无效数据" if 结果 is None or 结果 is False else 结果)
