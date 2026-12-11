from __future__ import annotations

from tkinter import simpledialog
from typing import Optional


def 输入小数(
    标题: str = "输入小数",
    内容: str = "请输入小数：",
    默认值: Optional[float] = None,
    *,
    最小值: Optional[float] = None,
    最大值: Optional[float] = None,
) -> Optional[float]:
    """弹出小数输入信息框，让用户输入一个数字。

    功能说明:
        这个函数用于弹出一个小输入框，让用户输入小数或整数。
        用户点击确定并输入有效数字时返回 float。
        用户点击取消或关闭弹窗时返回 None。
        可以限制最小值和最大值。

    Args:
        标题 (str): 输入框标题。 默认值为 '输入小数'。
        内容 (str): 输入框提示内容。 默认值为 '请输入小数：'。
        默认值 (float | None): 输入框默认显示的小数。
        最小值 (float | None): 允许输入的最小值。 默认值为 None。
        最大值 (float | None): 允许输入的最大值。 默认值为 None。

    Returns:
        float | None: 用户确认输入时返回小数。用户取消或失败返回 None。
    """
    try:
        参数 = {}
        if 默认值 is not None:
            参数["initialvalue"] = float(默认值)
        if 最小值 is not None:
            参数["minvalue"] = float(最小值)
        if 最大值 is not None:
            参数["maxvalue"] = float(最大值)
        return simpledialog.askfloat(str(标题), str(内容), **参数)
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 信息框 as 信息框模块

    print("===== 示例1：输入普通小数 =====")
    print("结果:", 信息框模块.输入小数("价格", "请输入价格："))

    print("\n===== 示例2：带默认值的小数输入 =====")
    print("结果:", 信息框模块.输入小数("折扣", "请输入折扣：", 默认值=0.8))

    print("\n===== 示例3：限制最小值和最大值 =====")
    print("结果:", 信息框模块.输入小数("比例", "请输入比例：", 最小值=0, 最大值=1))

    print("\n===== 示例4：边界情况，默认值传字符串数字也可以 =====")
    print("结果:", 信息框模块.输入小数("金额", "请输入金额：", 默认值="12.5"))

    print("\n===== 示例5：异常情况，默认值不是数字会返回 None =====")
    print("结果:", 信息框模块.输入小数("金额", "请输入金额：", 默认值="abc"))

    print("\n===== 示例6：应用场景-输入商品折扣 =====")
    折扣 = 信息框模块.输入小数("折扣", "请输入商品折扣：", 默认值=1.0, 最小值=0, 最大值=1)
    if 折扣 is not None:
        print("折扣:", 折扣)
    else:
        print("用户取消或输入无效")
