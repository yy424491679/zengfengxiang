from __future__ import annotations

from typing import Any, Callable, Optional


def 延时执行(窗口对象: Any, 延时毫秒: int, 回调函数: Callable[[], Any]) -> Optional[str]:
    """让父窗口在指定时间后执行一个函数。

    功能说明:
        这个函数用于延迟执行某个操作。
        延时单位是毫秒，1000 毫秒等于 1 秒。
        常用于延迟关闭窗口、延迟刷新界面、延迟弹出提示等场景。
        设置成功返回任务编号，失败返回 None。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。
        延时毫秒 (int): 延迟多少毫秒后执行。
        回调函数 (Callable[[], Any]): 时间到了以后要执行的函数。

    Returns:
        str | None: 成功时返回任务编号。失败时返回 None。
    """
    try:
        延时 = int(延时毫秒)
        if 延时 < 0 or not callable(回调函数):
            return None
        return str(窗口对象.after(延时, 回调函数))
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：1秒后打印内容 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("任务编号:", 父窗口模块.延时执行(窗口, 1000, lambda: print("执行了")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：延时关闭窗口 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("任务编号:", 父窗口模块.延时执行(窗口, 1000, 窗口.destroy))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：字符串数字也可以作为延时时间 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("任务编号:", 父窗口模块.延时执行(窗口, "500", lambda: print("半秒后执行")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，负数延时会返回 None =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.延时执行(窗口, -1, lambda: None))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，回调函数不是函数会返回 None =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.延时执行(窗口, 1000, "不是函数"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例6：应用场景-启动后延时刷新数据 =====")
    窗口 = 父窗口模块.创建("刷新工具", "420x260")
    print("任务编号:", 父窗口模块.延时执行(窗口, 1500, lambda: print("刷新数据")))
    if 窗口:
        窗口.destroy()
