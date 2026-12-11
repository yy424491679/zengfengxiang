from __future__ import annotations
from typing import Any
if __package__:
    from ._执行延迟刷新 import _执行延迟刷新
else:
    from _执行延迟刷新 import _执行延迟刷新


def _请求刷新背景图片布局(窗口对象: Any, 窗口大小: tuple[int, int]) -> None:
    """保存最新的目标尺寸。

    功能说明:
        保存最新的目标尺寸，取消仍在等待的旧刷新，再用计时器安排下一次刷新。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 持有背景标签、图片与布局状态的窗口。
        窗口大小 (tuple[int, int]): 用于本次重绘的窗口宽度和高度，单位为像素。

    Returns:
        None: 通过窗口定时器合并连续刷新请求，无返回值。
    """
    try:
        窗口对象._zfx_背景图片待刷新大小 = 窗口大小

        旧任务 = getattr(窗口对象, "_zfx_背景图片刷新任务", None)
        if 旧任务:
            try:
                窗口对象.after_cancel(旧任务)
            except Exception:
                pass

        新任务 = 窗口对象.after(16, lambda: _执行延迟刷新(窗口对象))
        窗口对象._zfx_背景图片刷新任务 = 新任务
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
    _请求刷新背景图片布局(窗口, (320, 200))
    print(窗口.method_calls)

    # 示例2：观察上一次的计时器
    窗口._zfx_背景图片刷新任务 = "after#0"
    _请求刷新背景图片布局(窗口, (320, 200))
    print(窗口.after_cancel.call_args_list)

    # 示例3：新窗口尺寸
    窗口.winfo_width.return_value = 640
    _请求刷新背景图片布局(窗口, (640, 200))
    print(窗口.method_calls[-2:])

    # 示例4：宽高缩到一个像素
    窗口.winfo_width.return_value = 窗口.winfo_height.return_value = 1
    _请求刷新背景图片布局(窗口, (1, 1))

    # 示例5：缺少窗口对象时
    print(_请求刷新背景图片布局(None, (320, 200)))

    # 示例6：应用场景，检查连续改变尺寸后的状态
    for 宽, 高 in [(320,200),(640,400)]:
        窗口.winfo_width.return_value = 宽
        窗口.winfo_height.return_value = 高
        _请求刷新背景图片布局(窗口, (宽, 高))
    print(窗口.method_calls)
