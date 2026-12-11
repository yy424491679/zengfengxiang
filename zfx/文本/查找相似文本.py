from collections.abc import Iterable
from difflib import SequenceMatcher
from heapq import nlargest
from math import isfinite


def 查找相似文本(文本: str, 候选: Iterable[str], *, 最多个数: int = 3,
            最低相似度: float = 0.6, 忽略大小写: bool = False) -> list[tuple[str, float]]:
    """从一组短名称中挑出与输入拼写最像的几项，按相似度从高到低返回 (候选原文, 分数)。

    功能说明:
        分数范围是 0 到 1，1 表示比较内容完全一致。它比较字符的排列，不判断两个词的意思。
        同分按输入顺序排列，完全相同的候选原文只计一次。可以传入生成器。空集合返回空列表。

    Args:
        文本 (str): 需要处理的原始字符串。
        候选 (Iterable[str]): 逐个提供用于比较的候选文本。
        最多个数 (int): 返回结果的最大条数。
        最低相似度 (float): 可接受的最低分数，范围是 0 到 1。
        忽略大小写 (bool): 是否在匹配时忽略字母大小写。

    Returns:
        list[tuple[str, float]]: 按分数降序排列的（候选原文，相似度）列表。

    Raises:
        TypeError: 请传入一个字符串和一组候选字符串；忽略大小写须为布尔值；每个候选都须为字符串。
        ValueError: 最多个数须为正整数；最低相似度须在 0 到 1 之间。
    """
    if not isinstance(文本, str) or isinstance(候选, (str, bytes)):
        raise TypeError("请传入一个字符串和一组候选字符串")
    if type(最多个数) is not int or 最多个数 < 1:
        raise ValueError("最多个数须为正整数")
    if isinstance(最低相似度, bool) or not isinstance(最低相似度, (int, float)) or not isfinite(最低相似度) or not 0 <= 最低相似度 <= 1:
        raise ValueError("最低相似度须在 0 到 1 之间")
    if not isinstance(忽略大小写, bool):
        raise TypeError("忽略大小写须为布尔值")
    目标 = 文本.casefold() if 忽略大小写 else 文本

    def 评分():
        已见 = set()
        for 名称 in 候选:
            if not isinstance(名称, str):
                raise TypeError("每个候选都须为字符串")
            if 名称 in 已见:
                continue
            已见.add(名称)
            对照 = 名称.casefold() if 忽略大小写 else 名称
            分数 = SequenceMatcher(None, 目标, 对照, autojunk=False).ratio()
            if 分数 >= 最低相似度:
                yield 名称, 分数

    return nlargest(最多个数, 评分(), key=lambda 项: 项[1])


if __name__ == "__main__":
    # 示例1：从商品名称中找接近的拼写
    print(查找相似文本("苹果汁", ["苹果汁", "苹果醋", "杯子"]))
    # 示例2：只取最高的一项
    print(查找相似文本("台灯", ["台灯", "桌面台灯"], 最多个数=1))
    # 示例3：忽略英文大小写
    print(查找相似文本("BOOK", ["book", "box"], 忽略大小写=True))
    # 示例4：没有候选
    print(查找相似文本("书桌", []))
    # 示例5：错误的分数范围
    try:
        查找相似文本("书", ["书"], 最低相似度=2)
    except ValueError as 错误:
        print(错误)
    # 示例6：把错拼的库存字段列出供人工核对
    标准字段 = ["product_id", "product_name", "price"]
    for 表头 in ["prodct_id", "prise"]:
        for 建议, 分数 in 查找相似文本(表头, 标准字段, 最多个数=1):
            print(表头, "可能对应", 建议, round(分数, 2))
