from __future__ import annotations

from typing import Any, Callable


def 设置关闭事件(窗口对象: Any, 回调函数: Callable[[], Any]) -> bool:
    """设置用户点击父窗口右上角关闭按钮时执行的函数。

    功能说明:
        这个函数用于接管父窗口右上角关闭按钮的行为。
        常用于关闭前询问是否保存、是否确认退出等场景。
        回调函数不需要参数。
        设置成功返回 True，设置失败返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。
        回调函数 (Callable[[], Any]): 用户点击关闭按钮时要执行的函数。

    Returns:
        bool: 设置成功返回 True。失败时返回 False。
    """
    try:
        if not callable(回调函数):
            return False
        窗口对象.protocol("WM_DELETE_WINDOW", 回调函数)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from tkinter import messagebox

    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：设置关闭时直接销毁窗口 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.设置关闭事件(窗口, 窗口.destroy))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：设置关闭时打印提示 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.设置关闭事件(窗口, lambda: print("准备关闭")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：设置关闭前确认 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")

    def 关闭前确认():
        if messagebox.askokcancel("确认", "确定关闭窗口吗？"):
            窗口.destroy()

    print("结果:", 父窗口模块.设置关闭事件(窗口, 关闭前确认))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，回调函数不是函数会返回 False =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.设置关闭事件(窗口, "不是函数"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 False =====")
    print("结果:", 父窗口模块.设置关闭事件(None, lambda: None))

    print("\n===== 示例6：应用场景-关闭前保存配置 =====")
    窗口 = 父窗口模块.创建("配置工具", "420x260")

    def 保存后关闭():
        print("保存配置")
        窗口.destroy()

    print("结果:", 父窗口模块.设置关闭事件(窗口, 保存后关闭))
    if 窗口:
        窗口.destroy()
