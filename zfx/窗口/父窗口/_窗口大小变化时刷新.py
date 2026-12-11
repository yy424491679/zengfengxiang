from __future__ import annotations
from typing import Any
if __package__:
    from ._请求刷新背景图片布局 import _请求刷新背景图片布局
else:
    from _请求刷新背景图片布局 import _请求刷新背景图片布局


def _窗口大小变化时刷新(事件: Any, 窗口对象: Any) -> None:
    """收到本窗口的尺寸变化事件时安排一次背景重绘。

    功能说明:
        收到本窗口的尺寸变化事件时安排一次背景重绘，忽略其他控件发来的事件。

    Args:
        事件 (tk.Event): Tk 传入的事件对象，包含触发控件、按键或鼠标信息。
        窗口对象 (tk.Tk | tk.Toplevel): 持有背景标签、图片与布局状态的窗口。

    Returns:
        None: 通过窗口安排刷新。忽略来自其他控件的事件，无返回值。
    """
    try:
        if getattr(事件, "widget", None) is not 窗口对象:
            return

        当前大小 = (max(int(getattr(事件, "width", 1)), 1), max(int(getattr(事件, "height", 1)), 1))
        最后大小 = getattr(窗口对象, "_zfx_背景图片最后窗口大小", None)
        if 当前大小 == 最后大小:
            return

        _请求刷新背景图片布局(窗口对象, 当前大小)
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
    _窗口大小变化时刷新(SimpleNamespace(widget=窗口, width=320, height=200), 窗口)
    print(窗口.method_calls)

    # 示例2：观察上一次的计时器
    窗口._zfx_背景图片刷新任务 = "after#0"
    _窗口大小变化时刷新(SimpleNamespace(widget=窗口, width=320, height=200), 窗口)
    print(窗口.after_cancel.call_args_list)

    # 示例3：新窗口尺寸
    窗口.winfo_width.return_value = 640
    _窗口大小变化时刷新(SimpleNamespace(widget=窗口, width=640, height=200), 窗口)
    print(窗口.method_calls[-2:])

    # 示例4：宽高缩到一个像素
    窗口.winfo_width.return_value = 窗口.winfo_height.return_value = 1
    _窗口大小变化时刷新(SimpleNamespace(widget=窗口, width=1, height=1), 窗口)

    # 示例5：缺少窗口对象时
    print(_窗口大小变化时刷新(SimpleNamespace(widget=None, width=320, height=200), None))

    # 示例6：应用场景，检查连续改变尺寸后的状态
    for 宽, 高 in [(320,200),(640,400)]:
        窗口.winfo_width.return_value = 宽
        窗口.winfo_height.return_value = 高
        _窗口大小变化时刷新(SimpleNamespace(widget=窗口, width=宽, height=高), 窗口)
    print(窗口.method_calls)
