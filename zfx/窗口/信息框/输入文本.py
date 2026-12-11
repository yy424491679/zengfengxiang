from __future__ import annotations

from tkinter import simpledialog
from typing import Optional


def 输入文本(标题: str = "输入", 内容: str = "请输入内容：", 默认值: str = "") -> Optional[str]:
    """弹出文本输入信息框，让用户输入一段文字。

    功能说明:
        这个函数用于弹出一个小输入框，让用户输入文本。
        用户点击确定时返回输入的字符串。
        用户点击取消或关闭弹窗时返回 None。
        常用于输入名称、关键词、备注、路径等简单文本。

    Args:
        标题 (str): 输入框标题。 默认值为 '输入'。
        内容 (str): 输入框提示内容。 默认值为 '请输入内容：'。
        默认值 (str): 输入框默认显示的内容。

    Returns:
        str | None: 用户确认输入时返回字符串。用户取消或失败返回 None。
    """
    try:
        return simpledialog.askstring(str(标题), str(内容), initialvalue=str(默认值))
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 信息框 as 信息框模块

    print("===== 示例1：输入普通文本 =====")
    print("结果:", 信息框模块.输入文本("输入", "请输入用户名："))

    print("\n===== 示例2：带默认值的文本输入 =====")
    print("结果:", 信息框模块.输入文本("输入", "请输入城市：", 默认值="深圳"))

    print("\n===== 示例3：标题为空 =====")
    print("结果:", 信息框模块.输入文本("", "请输入内容："))

    print("\n===== 示例4：内容为空 =====")
    print("结果:", 信息框模块.输入文本("输入", ""))

    print("\n===== 示例5：默认值传数字也会转成文本 =====")
    print("结果:", 信息框模块.输入文本("输入", "请输入编号：", 默认值=123))

    print("\n===== 示例6：应用场景-输入搜索关键词 =====")
    关键词 = 信息框模块.输入文本("搜索", "请输入搜索关键词：")
    if 关键词:
        print("开始搜索:", 关键词)
    else:
        print("没有输入关键词")
