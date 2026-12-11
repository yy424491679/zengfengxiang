from __future__ import annotations
from typing import Any
if __package__:
    from ._获取拉伸后的缓存图片 import _获取拉伸后的缓存图片
    from ._计算摆放位置 import _计算摆放位置
else:
    from _获取拉伸后的缓存图片 import _获取拉伸后的缓存图片
    from _计算摆放位置 import _计算摆放位置


def _刷新背景图片布局(窗口对象: Any) -> None:
    """根据窗口尺寸和显示方式调整背景图的位置、大小和标签。

    功能说明:
        优先采用待处理的窗口尺寸调整图片和标签，还没有背景标签或图片时直接结束。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 持有背景标签、图片与布局状态的窗口。

    Returns:
        None: 直接更新背景标签，无返回值。
    """
    try:
        背景标签 = getattr(窗口对象, "_zfx_背景图片标签", None)
        原图 = getattr(窗口对象, "_zfx_背景图片原图", None)
        显示方式 = getattr(窗口对象, "_zfx_背景图片显示方式", "拉伸")
        if 背景标签 is None or 原图 is None:
            return

        待刷新大小 = getattr(窗口对象, "_zfx_背景图片待刷新大小", None)
        if isinstance(待刷新大小, tuple) and len(待刷新大小) == 2:
            窗口宽度 = max(int(待刷新大小[0]), 1)
            窗口高度 = max(int(待刷新大小[1]), 1)
        else:
            窗口宽度 = max(int(窗口对象.winfo_width()), 1)
            窗口高度 = max(int(窗口对象.winfo_height()), 1)

        图片宽度 = int(原图.width())
        图片高度 = int(原图.height())

        if 显示方式 == "拉伸":
            显示图片 = _获取拉伸后的缓存图片(窗口对象, 原图, 窗口宽度, 窗口高度)
            背景标签.place(x=0, y=0, width=窗口宽度, height=窗口高度)
        else:
            显示图片 = 原图
            左侧位置, 顶部位置 = _计算摆放位置(显示方式, 窗口宽度, 窗口高度, 图片宽度, 图片高度)
            背景标签.place(x=左侧位置, y=顶部位置, width=图片宽度, height=图片高度)

        背景标签.configure(image=显示图片)
        背景标签.image = 显示图片
        背景标签.lower()
        窗口对象._zfx_背景图片最后窗口大小 = (窗口宽度, 窗口高度)
        窗口对象._zfx_背景图片待刷新大小 = None
    except Exception:
        pass


if __name__ == "__main__":
    # 示例1：普通窗口
    from types import SimpleNamespace
    from unittest.mock import Mock
    窗口 = Mock(spec=["after", "after_cancel", "winfo_width", "winfo_height", "unbind"])
    窗口.winfo_width.return_value = 320
    窗口.winfo_height.return_value = 200
    窗口.after.return_value = "after#1"
    _刷新背景图片布局(窗口)
    print(窗口.method_calls)

    # 示例2：观察上一次的计时器
    窗口._zfx_背景图片刷新任务 = "after#0"
    _刷新背景图片布局(窗口)
    print(窗口.after_cancel.call_args_list)

    # 示例3：新窗口尺寸
    窗口.winfo_width.return_value = 640
    _刷新背景图片布局(窗口)
    print(窗口.method_calls[-2:])

    # 示例4：宽高缩到一个像素
    窗口.winfo_width.return_value = 窗口.winfo_height.return_value = 1
    _刷新背景图片布局(窗口)

    # 示例5：缺少窗口对象时
    print(_刷新背景图片布局(None))

    # 示例6：应用场景，检查连续改变尺寸后的状态
    for 宽, 高 in [(320,200),(640,400)]:
        窗口.winfo_width.return_value = 宽
        窗口.winfo_height.return_value = 高
        _刷新背景图片布局(窗口)
    print(窗口.method_calls)
