from __future__ import annotations

from typing import Any


def 全屏(窗口对象: Any) -> bool:
    """让父窗口进入全屏模式。

    功能说明:
        这个函数用于让父窗口占满整个屏幕。
        常用于展示大屏、监控界面、演示工具等场景。
        进入全屏后可以用 父窗口.退出全屏() 恢复。
        设置成功返回 True，设置失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        bool: 设置成功返回 True。失败时返回 False。
    """
    try:
        窗口对象.attributes("-fullscreen", True)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    # 六个场景共用一个窗口，退出全屏后再进入下一种状态。
    窗口 = 父窗口模块.创建("全屏演示", "400x300")
    if 窗口 is None:
        print("无法创建演示窗口。")
    else:
        try:
            print("示例1：普通窗口进入全屏")
            print("结果:", 全屏(窗口))
            父窗口模块.退出全屏(窗口)

            print("示例2：最大化后进入全屏")
            父窗口模块.最大化(窗口)
            print("结果:", 全屏(窗口))
            父窗口模块.退出全屏(窗口)
            窗口.state("normal")

            print("示例3：固定大小窗口进入全屏")
            窗口.resizable(False, False)
            print("结果:", 全屏(窗口))
            父窗口模块.退出全屏(窗口)
            窗口.resizable(True, True)

            print("示例4：对已经全屏的窗口再次调用")
            全屏(窗口)
            print("结果:", 全屏(窗口))
            父窗口模块.退出全屏(窗口)

            print("示例5：缺少窗口对象")
            print("结果:", 全屏(None))

            print("示例6：应用场景：显示值班监控大屏")
            窗口.title("值班监控")
            已全屏 = 全屏(窗口)
            print("大屏状态:", "已进入全屏" if 已全屏 else "保留普通窗口")
        finally:
            父窗口模块.退出全屏(窗口)
            窗口.update_idletasks()
            窗口.destroy()
