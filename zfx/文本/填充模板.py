from collections.abc import Mapping
from string import Formatter


def 填充模板(模板: str, 字段: Mapping, *, 保留缺失字段: bool = False) -> str:
    """把模板中用花括号标明的字段替换为字典中的值，例如把「{姓名}」填成「小周」。

    功能说明:
        字段名须是独立的标识符，可以写中文。支持 {金额:.2f} 等格式及 {{、}} 字面括号。
        缺少字段默认抛出 KeyError，设为保留时留下该字段名和格式。格式错误抛出 ValueError。
        不支持属性查找、下标、嵌套占位符和 !r 等转换。

    Args:
        模板 (str): 含有花括号字段的文本，例如“欢迎 {姓名}”。
        字段 (Mapping): 字段名与实际值的映射，例如 {"姓名": "小周"}。
        保留缺失字段 (bool): 开启后保留未提供的占位符；关闭时遇到缺失字段会报错。

    Returns:
        str: 按字段替换后得到的完整文本。

    Raises:
        KeyError: 字典缺少模板所需的字段，且未开启保留缺失字段。
        TypeError: 模板须为字符串，字段须为映射；保留缺失字段须为布尔值。
        ValueError: 请使用独立的字段名和固定格式，例如 {金额:.2f}。
    """
    if not isinstance(模板, str) or not isinstance(字段, Mapping):
        raise TypeError("模板须为字符串，字段须为映射")
    if not isinstance(保留缺失字段, bool):
        raise TypeError("保留缺失字段须为布尔值")
    片段 = []
    for 常量, 名称, 格式, 转换 in Formatter().parse(模板):
        片段.append(常量)
        if 名称 is None:
            continue
        if not 名称.isidentifier() or 转换 is not None or "{" in 格式 or "}" in 格式:
            raise ValueError("请使用独立的字段名和固定格式，例如 {金额:.2f}")
        if 名称 in 字段:
            片段.append(format(字段[名称], 格式))
        elif 保留缺失字段:
            片段.append("{" + 名称 + (":" + 格式 if 格式 else "") + "}")
        else:
            raise KeyError(名称)
    return "".join(片段)


if __name__ == "__main__":
    # 示例1：用姓名生成问候语
    print(填充模板("你好，{姓名}", {"姓名": "小周"}))
    # 示例2：将数值显示成两位小数
    print(填充模板("共 {金额:.2f} 元", {"金额": 6.5}))
    # 示例3：双花括号表示原文中的花括号
    print(填充模板("示意 {{编号}}", {}))
    # 示例4：只填入已知字段
    print(填充模板("{日期}交给{姓名}", {"姓名": "小周"}, 保留缺失字段=True))
    # 示例5：必填金额缺失
    try:
        填充模板("金额 {金额}", {})
    except KeyError as 错误:
        print("缺少字段", 错误.args[0])
    # 示例6：为当天的订单逐条生成回执
    for 订单 in [{"编号": "A01", "金额": 12.5}, {"编号": "B03", "金额": 8}]:
        print(填充模板("订单 {编号} 已登记，应付 {金额:.2f} 元。", 订单))
