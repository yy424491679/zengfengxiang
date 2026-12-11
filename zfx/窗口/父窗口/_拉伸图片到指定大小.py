from __future__ import annotations
import math
import tkinter as tk


def _拉伸图片到指定大小(原图: tk.PhotoImage, 目标宽度: int, 目标高度: int) -> tk.PhotoImage:
    """根据原图和目标宽高计算放大、缩小比例。

    功能说明:
        根据原图和目标宽高计算放大、缩小比例，返回适合显示的 Tk 图片。

    Args:
        原图 (tk.PhotoImage): 需要显示或缩放的原始 Tk 图片。
        目标宽度 (int): 调整后图片的目标宽度，单位为像素。
        目标高度 (int): 调整后图片的目标高度，单位为像素。

    Returns:
        tk.PhotoImage: 用于显示的缩放图片。目标尺寸与原尺寸相同时复用原图。
    """
    原宽度 = max(int(原图.width()), 1)
    原高度 = max(int(原图.height()), 1)
    目标宽度 = max(int(目标宽度), 1)
    目标高度 = max(int(目标高度), 1)

    if 原宽度 == 目标宽度 and 原高度 == 目标高度:
        return 原图

    处理中图片 = 原图

    if 目标宽度 < 原宽度 or 目标高度 < 原高度:
        预缩小倍数X = max(math.ceil(原宽度 / 目标宽度), 1)
        预缩小倍数Y = max(math.ceil(原高度 / 目标高度), 1)
        if 预缩小倍数X > 1 or 预缩小倍数Y > 1:
            处理中图片 = 处理中图片.subsample(预缩小倍数X, 预缩小倍数Y)

    当前宽度 = max(int(处理中图片.width()), 1)
    当前高度 = max(int(处理中图片.height()), 1)

    宽度公约数 = math.gcd(当前宽度, 目标宽度)
    高度公约数 = math.gcd(当前高度, 目标高度)

    横向放大倍数 = max(目标宽度 // 宽度公约数, 1)
    纵向放大倍数 = max(目标高度 // 高度公约数, 1)
    横向缩小倍数 = max(当前宽度 // 宽度公约数, 1)
    纵向缩小倍数 = max(当前高度 // 高度公约数, 1)

    return 处理中图片.zoom(横向放大倍数, 纵向放大倍数).subsample(横向缩小倍数, 纵向缩小倍数)


if __name__ == "__main__":
    # 示例1：保持原始尺寸
    from types import SimpleNamespace
    from unittest.mock import MagicMock
    原图 = MagicMock()
    原图.width.return_value = 12
    原图.height.return_value = 8
    窗口 = SimpleNamespace()
    print(_拉伸图片到指定大小(原图,12,8) is 原图)

    # 示例2：生成放大图
    _拉伸图片到指定大小(原图,24,16)
    print(原图.zoom.call_args_list)

    # 示例3：生成缩小图
    _拉伸图片到指定大小(原图,6,4)
    print(原图.subsample.call_args_list)

    # 示例4：目标为单个像素
    结果 = _拉伸图片到指定大小(原图,1,1)
    print(结果 is not None)

    # 示例5：非数字宽度
    try:
        _拉伸图片到指定大小(原图,"宽",8)
    except (TypeError,ValueError):
        print("目标宽度应为数字")

    # 示例6：应用场景，为两个预览区域准备缩略图
    预览图 = {大小: _拉伸图片到指定大小(原图,*大小) for 大小 in [(6,4),(24,16)]}
    print("已准备", len(预览图), "个尺寸")
