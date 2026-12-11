from __future__ import annotations

from tkinter import simpledialog
from typing import Optional


def 输入整数(
    标题: str = "输入整数",
    内容: str = "请输入整数：",
    默认值: Optional[int] = None,
    *,
    最小值: Optional[int] = None,
    最大值: Optional[int] = None,
) -> Optional[int]:
    """弹出整数输入信息框，让用户输入一个整数。

    功能说明:
        这个函数用于弹出一个小输入框，让用户输入整数。
        用户点击确定并输入有效整数时返回 int。
        用户点击取消或关闭弹窗时返回 None。
        可以限制最小值和最大值。

    Args:
        标题 (str): 输入框标题。 默认值为 '输入整数'。
        内容 (str): 输入框提示内容。 默认值为 '请输入整数：'。
        默认值 (int | None): 输入框默认显示的整数。
        最小值 (int | None): 允许输入的最小值。 默认值为 None。
        最大值 (int | None): 允许输入的最大值。 默认值为 None。

    Returns:
        int | None: 用户确认输入时返回整数。用户取消或失败返回 None。
    """
    try:
        参数 = {}
        if 默认值 is not None:
            参数["initialvalue"] = int(默认值)
        if 最小值 is not None:
            参数["minvalue"] = int(最小值)
        if 最大值 is not None:
            参数["maxvalue"] = int(最大值)
        return simpledialog.askinteger(str(标题), str(内容), **参数)
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 信息框 as 信息框模块

    print("===== 示例1：输入普通整数 =====")
    print("结果:", 信息框模块.输入整数("数量", "请输入数量："))

    print("\n===== 示例2：带默认值的整数输入 =====")
    print("结果:", 信息框模块.输入整数("数量", "请输入数量：", 默认值=10))

    print("\n===== 示例3：限制最小值和最大值 =====")
    print("结果:", 信息框模块.输入整数("年龄", "请输入年龄：", 最小值=0, 最大值=120))

    print("\n===== 示例4：边界情况，默认值传字符串数字也可以 =====")
    print("结果:", 信息框模块.输入整数("编号", "请输入编号：", 默认值="100"))

    print("\n===== 示例5：异常情况，默认值不是整数会返回 None =====")
    print("结果:", 信息框模块.输入整数("编号", "请输入编号：", 默认值="abc"))

    print("\n===== 示例6：应用场景-输入要处理的线程数量 =====")
    线程数 = 信息框模块.输入整数("线程数量", "请输入线程数量：", 默认值=5, 最小值=1, 最大值=50)
    if 线程数 is not None:
        print("线程数量:", 线程数)
    else:
        print("用户取消或输入无效")
