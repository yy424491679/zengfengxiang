from __future__ import annotations
from typing import Any
if __package__:
    from ._刷新背景图片布局 import _刷新背景图片布局
else:
    from _刷新背景图片布局 import _刷新背景图片布局


def _执行延迟刷新(窗口对象: Any) -> None:
    """清除已执行的计时任务编号。

    功能说明:
        清除已执行的计时任务编号，并使用最新的窗口尺寸重新摆放背景图。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 持有背景标签、图片与布局状态的窗口。

    Returns:
        None: 直接更新背景布局，无返回值。
    """
    try:
        窗口对象._zfx_背景图片刷新任务 = None
        _刷新背景图片布局(窗口对象)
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
    _执行延迟刷新(窗口)
    print(窗口.method_calls)

    # 示例2：观察上一次的计时器
    窗口._zfx_背景图片刷新任务 = "after#0"
    _执行延迟刷新(窗口)
    print(窗口.after_cancel.call_args_list)

    # 示例3：新窗口尺寸
    窗口.winfo_width.return_value = 640
    _执行延迟刷新(窗口)
    print(窗口.method_calls[-2:])

    # 示例4：宽高缩到一个像素
    窗口.winfo_width.return_value = 窗口.winfo_height.return_value = 1
    _执行延迟刷新(窗口)

    # 示例5：缺少窗口对象时
    print(_执行延迟刷新(None))

    # 示例6：应用场景，检查连续改变尺寸后的状态
    for 宽, 高 in [(320,200),(640,400)]:
        窗口.winfo_width.return_value = 宽
        窗口.winfo_height.return_value = 高
        _执行延迟刷新(窗口)
    print(窗口.method_calls)
