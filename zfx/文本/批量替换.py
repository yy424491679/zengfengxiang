import re
from collections.abc import Mapping


def 批量替换(文本: str, 替换表: Mapping[str, str], *, 最大替换次数: int | None = None) -> str:
    """按字典把原文中的多个关键词替换为新文字。

    功能说明:
        在同一起点遇到多个关键词时优先选择最长的。

        从左到右替换互不重叠的命中。只检查原文一次，替换进去的文字不会再次参与匹配。
        键和值都按字面处理，空值用于删除对应文字，空键无效。空替换表返回原文。
        最大替换次数是全表共用的上限，None 表示不限，0 表示原样返回。

    Args:
        文本 (str): 需要处理的原始字符串。
        替换表 (Mapping[str, str]): 键为要寻找的原文，值为对应的新文字；空值字符串表示删除该段。
        最大替换次数 (int | None): 总共最多替换多少次；None 表示不限，0 表示保留原文。

    Returns:
        str: 完成所有匹配替换后的新文本。

    Raises:
        TypeError: 文本应为字符串，替换表应为映射，例如字典；最大替换次数应为整数或 None；替换表的键和值都应是字符串。
        ValueError: 最大替换次数不能是负数；替换表的键不能为空串。
    """
    if not isinstance(文本, str) or not isinstance(替换表, Mapping):
        raise TypeError("文本应为字符串，替换表应为映射，例如字典")
    if 最大替换次数 is not None:
        if type(最大替换次数) is not int:
            raise TypeError("最大替换次数应为整数或 None")
        if 最大替换次数 < 0:
            raise ValueError("最大替换次数不能是负数")
    替换项 = dict(替换表)
    for 旧文, 新文 in 替换项.items():
        if not isinstance(旧文, str) or not isinstance(新文, str):
            raise TypeError("替换表的键和值都应是字符串")
        if not 旧文:
            raise ValueError("替换表的键不能为空串")
    if not 替换项 or 最大替换次数 == 0:
        return 文本
    模式 = "|".join(re.escape(键) for 键 in sorted(替换项, key=len, reverse=True))
    上限 = 0 if 最大替换次数 is None else min(最大替换次数, len(文本))
    return re.sub(模式, lambda 命中: 替换项[命中.group()], 文本, count=上限)


if __name__ == "__main__":


    # 示例1：替换多个关键词
    print(批量替换("红灯和绿灯", {"红灯": "停", "绿灯": "行"}))

    # 示例2：同一起点优先最长
    print(批量替换("数据库和数据", {"数据": "资料", "数据库": "资料库"}))

    # 示例3：只替换原文
    print(批量替换("甲乙", {"甲": "乙", "乙": "丙"}))

    # 示例4：限制总次数或删除文字
    print(批量替换("!!!", {"!": ""}, 最大替换次数=2))

    # 示例5：空键没有意义
    try:
        批量替换("abc", {"": "x"})
    except ValueError as 错误:
        print(错误)

    # 示例6：按工单术语表更新状态，保留原始工作流顺序
    工单 = "待审核 -> 审核中 -> 已审核"
    术语 = {"待审核": "待复核", "审核中": "复核中", "已审核": "已完成"}
    print(批量替换(工单, 术语))
