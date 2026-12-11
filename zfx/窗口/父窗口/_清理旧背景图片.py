from __future__ import annotations
from typing import Any


def _清理旧背景图片(窗口对象: Any) -> None:
    """取消旧背景图的计时任务、解除事件绑定。

    功能说明:
        取消旧背景图的计时任务、解除事件绑定，并清除窗口保存的背景资源。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 持有背景标签、图片与布局状态的窗口。

    Returns:
        None: 直接取消事件和任务、释放旧背景，无返回值。
    """
    try:
        绑定编号 = getattr(窗口对象, "_zfx_背景图片配置绑定编号", None)
        if 绑定编号:
            窗口对象.unbind("<Configure>", 绑定编号)
    except Exception:
        pass

    try:
        刷新任务 = getattr(窗口对象, "_zfx_背景图片刷新任务", None)
        if 刷新任务:
            窗口对象.after_cancel(刷新任务)
    except Exception:
        pass

    try:
        启动刷新任务 = getattr(窗口对象, "_zfx_背景图片启动刷新任务", None)
        if 启动刷新任务:
            窗口对象.after_cancel(启动刷新任务)
    except Exception:
        pass

    背景标签 = getattr(窗口对象, "_zfx_背景图片标签", None)
    if 背景标签 is not None:
        try:
            背景标签.destroy()
        except Exception:
            pass

    for 属性名 in (
        "_zfx_背景图片原图",
        "_zfx_背景图片标签",
        "_zfx_背景图片路径",
        "_zfx_背景图片显示方式",
        "_zfx_背景图片缓存",
        "_zfx_背景图片配置绑定编号",
        "_zfx_背景图片最后窗口大小",
        "_zfx_背景图片待刷新大小",
        "_zfx_背景图片刷新任务",
        "_zfx_背景图片启动刷新任务",
    ):
        try:
            if hasattr(窗口对象, 属性名):
                delattr(窗口对象, 属性名)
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
    _清理旧背景图片(窗口)
    print(窗口.method_calls)

    # 示例2：观察上一次的计时器
    窗口._zfx_背景图片刷新任务 = "after#0"
    _清理旧背景图片(窗口)
    print(窗口.after_cancel.call_args_list)

    # 示例3：新窗口尺寸
    窗口.winfo_width.return_value = 640
    _清理旧背景图片(窗口)
    print(窗口.method_calls[-2:])

    # 示例4：宽高缩到一个像素
    窗口.winfo_width.return_value = 窗口.winfo_height.return_value = 1
    _清理旧背景图片(窗口)

    # 示例5：缺少窗口对象时
    print(_清理旧背景图片(None))

    # 示例6：应用场景，检查连续改变尺寸后的状态
    for 宽, 高 in [(320,200),(640,400)]:
        窗口.winfo_width.return_value = 宽
        窗口.winfo_height.return_value = 高
        _清理旧背景图片(窗口)
    print(窗口.method_calls)
