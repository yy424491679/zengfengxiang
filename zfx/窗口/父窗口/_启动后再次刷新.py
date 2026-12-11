from __future__ import annotations
from typing import Any
if __package__:
    from ._请求刷新背景图片布局 import _请求刷新背景图片布局
else:
    from _请求刷新背景图片布局 import _请求刷新背景图片布局


def _启动后再次刷新(窗口对象: Any) -> None:
    """窗口完成第一次布局后。

    功能说明:
        窗口完成第一次布局后，读取实际宽高，再安排一次背景重绘。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 持有背景标签、图片与布局状态的窗口。

    Returns:
        None: 通过窗口安排后台布局刷新，无返回值。
    """
    try:
        窗口对象._zfx_背景图片启动刷新任务 = None
        当前大小 = (
            max(int(窗口对象.winfo_width()), 1),
            max(int(窗口对象.winfo_height()), 1),
        )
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
    _启动后再次刷新(窗口)
    print(窗口.method_calls)

    # 示例2：观察上一次的计时器
    窗口._zfx_背景图片刷新任务 = "after#0"
    _启动后再次刷新(窗口)
    print(窗口.after_cancel.call_args_list)

    # 示例3：新窗口尺寸
    窗口.winfo_width.return_value = 640
    _启动后再次刷新(窗口)
    print(窗口.method_calls[-2:])

    # 示例4：宽高缩到一个像素
    窗口.winfo_width.return_value = 窗口.winfo_height.return_value = 1
    _启动后再次刷新(窗口)

    # 示例5：缺少窗口对象时
    print(_启动后再次刷新(None))

    # 示例6：应用场景，检查连续改变尺寸后的状态
    for 宽, 高 in [(320,200),(640,400)]:
        窗口.winfo_width.return_value = 宽
        窗口.winfo_height.return_value = 高
        _启动后再次刷新(窗口)
    print(窗口.method_calls)
