from bisect import bisect_left, bisect_right


def 取出中间文本_批量(
    欲取全文本,
    前面文本,
    后面文本,
    起始搜寻位置=None,
    是否不区分大小写=False,
):
    """从文本中取出所有位于两个边界之间的内容。

    功能说明:
        - 查找前面文本和后面文本之间的所有中间内容。
        - 每次匹配完成后，会从后面文本的末尾继续查找下一组边界。
        - 可以指定起始搜寻位置，也可以选择是否不区分大小写。
        - 找不到匹配内容或发生异常时返回空列表。

    Args:
        欲取全文本 (str): 要搜索的完整文本。
        前面文本 (str): 中间内容左侧的边界文本。
        后面文本 (str): 中间内容右侧的边界文本。
        起始搜寻位置 (int | None): 从哪里开始搜索，默认 None 表示从头开始。
        是否不区分大小写 (bool): True 表示查找时忽略大小写。

    Returns:
        list[str]: 成功时返回所有中间文本组成的列表；找不到或失败时返回空列表。

    Notes:
        - 返回内容保持原文大小写，不会因为忽略大小写而改变内容。
        - 空的前面文本或后面文本不会作为有效边界。
        - 如果边界嵌套或重叠，按从左到右的顺序提取非重叠结果。
    """
    try:
        if not isinstance(欲取全文本, str):
            return []
        if not isinstance(前面文本, str) or not isinstance(后面文本, str):
            return []
        if not 前面文本 or not 后面文本:
            return []
        if 起始搜寻位置 is not None and not isinstance(起始搜寻位置, int):
            return []

        搜索文本 = 欲取全文本
        搜索前边界 = 前面文本
        搜索后边界 = 后面文本
        if 是否不区分大小写:
            搜索文本 = 搜索文本.lower()
            搜索前边界 = 搜索前边界.lower()
            搜索后边界 = 搜索后边界.lower()

        搜索位置 = 0 if 起始搜寻位置 is None else 起始搜寻位置
        原文边界 = None
        if len(搜索文本) != len(欲取全文本):
            # 例如 İ 转小写后占两个字符，仍要按原文的位置截取。
            原文边界 = [0]
            for 字符 in 欲取全文本:
                原文边界.append(原文边界[-1] + len(字符.lower()))
            原文起点 = slice(搜索位置, None).indices(len(欲取全文本))[0]
            搜索位置 = 原文边界[原文起点]
        结果 = []

        while True:
            前边界位置 = 搜索文本.find(搜索前边界, 搜索位置)
            if 前边界位置 == -1:
                break

            内容开始位置 = 前边界位置 + len(搜索前边界)
            后边界位置 = 搜索文本.find(搜索后边界, 内容开始位置)
            if 后边界位置 == -1:
                break

            if 原文边界 is None:
                结果.append(欲取全文本[内容开始位置:后边界位置])
            else:
                开始 = bisect_left(原文边界, 内容开始位置)
                结束 = bisect_right(原文边界, 后边界位置) - 1
                结果.append(欲取全文本[开始:结束])
            搜索位置 = 后边界位置 + len(搜索后边界)

        return 结果
    except Exception:
        return []


if __name__ == "__main__":
    print("===== 示例1：提取多个中间文本 =====")
    print("结果:", 取出中间文本_批量("A[第一个]B[第二个]C", "[", "]"))

    print("\n===== 示例2：没有匹配内容 =====")
    print("结果:", 取出中间文本_批量("A-B-C", "[", "]"))

    print("\n===== 示例3：忽略大小写并保留原文 =====")
    print("结果:", 取出中间文本_批量("<A>Hello</a><A>World</a>", "<a>", "</a>", 是否不区分大小写=True))

    print("\n===== 示例4：从指定位置开始查找 =====")
    print("结果:", 取出中间文本_批量("[旧][新1][新2]", "[", "]", 3))

    print("\n===== 示例5：边界不完整 =====")
    print("结果:", 取出中间文本_批量("A[内容]B[未完成", "[", "]"))

    print("\n===== 示例6：应用场景-提取多个标题 =====")
    html = "<title>首页</title><title>商品详情</title>"
    print("标题:", 取出中间文本_批量(html, "<title>", "</title>"))

    print("\n===== 示例7：应用场景-提取多个标题 =====")
    html = "<title>首<title>页</title><title>商品详情</title>"
    print("标题:", 取出中间文本_批量(html, "<title>", "</title>"))
