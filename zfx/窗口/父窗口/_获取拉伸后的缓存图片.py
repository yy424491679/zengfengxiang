from __future__ import annotations
from typing import Any
import tkinter as tk
if __package__:
    from ._拉伸图片到指定大小 import _拉伸图片到指定大小
else:
    from _拉伸图片到指定大小 import _拉伸图片到指定大小


def _获取拉伸后的缓存图片(窗口对象: Any, 原图: tk.PhotoImage, 目标宽度: int, 目标高度: int) -> tk.PhotoImage:
    """按目标宽高复用已缩放的图片。

    功能说明:
        按目标宽高复用已缩放的图片，新尺寸会生成图片并写入窗口缓存。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 持有背景标签、图片与布局状态的窗口。
        原图 (tk.PhotoImage): 需要显示或缩放的原始 Tk 图片。
        目标宽度 (int): 调整后图片的目标宽度，单位为像素。
        目标高度 (int): 调整后图片的目标高度，单位为像素。

    Returns:
        tk.PhotoImage: 缓存中的显示图片，首次按此尺寸请求时创建。
    """
    缓存 = getattr(窗口对象, "_zfx_背景图片缓存", None)
    if not isinstance(缓存, dict):
        缓存 = {}
        窗口对象._zfx_背景图片缓存 = 缓存

    缓存键 = (目标宽度, 目标高度)
    if 缓存键 in 缓存:
        return 缓存[缓存键]

    显示图片 = _拉伸图片到指定大小(原图, 目标宽度, 目标高度)
    缓存[缓存键] = 显示图片

    if len(缓存) > 4:
        保留键 = {缓存键}
        for 旧键 in list(缓存.keys()):
            if 旧键 not in 保留键:
                del 缓存[旧键]
    return 显示图片


if __name__ == "__main__":
    # 示例1：保持原始尺寸
    from types import SimpleNamespace
    from unittest.mock import MagicMock
    原图 = MagicMock()
    原图.width.return_value = 12
    原图.height.return_value = 8
    窗口 = SimpleNamespace()
    print(_获取拉伸后的缓存图片(窗口, 原图,12,8) is 原图)

    # 示例2：生成放大图
    _获取拉伸后的缓存图片(窗口, 原图,24,16)
    print(原图.zoom.call_args_list)

    # 示例3：生成缩小图
    _获取拉伸后的缓存图片(窗口, 原图,6,4)
    print(原图.subsample.call_args_list)

    # 示例4：目标为单个像素
    结果 = _获取拉伸后的缓存图片(窗口, 原图,1,1)
    print(结果 is not None)

    # 示例5：非数字宽度
    try:
        _获取拉伸后的缓存图片(窗口, 原图,"宽",8)
    except (TypeError,ValueError):
        print("目标宽度应为数字")

    # 示例6：应用场景，为两个预览区域准备缩略图
    预览图 = {大小: _获取拉伸后的缓存图片(窗口, 原图,*大小) for 大小 in [(6,4),(24,16)]}
    print("已准备", len(预览图), "个尺寸")
