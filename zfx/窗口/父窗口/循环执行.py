from __future__ import annotations

from typing import Any, Callable, Optional


def 循环执行(窗口对象: Any, 间隔毫秒: int, 回调函数: Callable[[], Any]) -> Optional[str]:
    """让父窗口按固定间隔重复执行一个函数。

    功能说明:
        这个函数用于定时重复执行某个操作。
        间隔单位是毫秒，1000 毫秒等于 1 秒。
        常用于刷新时间、刷新进度、定时检查任务状态等场景。
        设置成功返回第一次定时任务编号，失败返回 None。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。
        间隔毫秒 (int): 每隔多少毫秒执行一次。
        回调函数 (Callable[[], Any]): 每次时间到了要执行的函数。

    Returns:
        str | None: 成功时返回第一次任务编号。失败时返回 None。
    """
    try:
        间隔 = int(间隔毫秒)
        if 间隔 <= 0 or not callable(回调函数):
            return None

        任务状态 = {"是否继续": True, "当前任务编号": None}

        def 执行并继续():
            """执行一次定时任务，并安排下一次调用。

            功能说明:
                检查任务是否仍启用，在回调结束时更新下一次执行的定时任务编号。

            Returns:
                None: 任务以回调方式运行，无单独返回结果。
            """
            if not 任务状态["是否继续"]:
                return
            try:
                回调函数()
            finally:
                if 任务状态["是否继续"]:
                    任务状态["当前任务编号"] = str(窗口对象.after(间隔, 执行并继续))

        第一次任务编号 = str(窗口对象.after(间隔, 执行并继续))
        任务状态["当前任务编号"] = 第一次任务编号
        任务表 = getattr(窗口对象, "_zfx_父窗口循环任务表", None)
        if not isinstance(任务表, dict):
            任务表 = {}
            窗口对象._zfx_父窗口循环任务表 = 任务表
        任务表[第一次任务编号] = 任务状态
        return 第一次任务编号
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：每秒打印一次内容 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("任务编号:", 父窗口模块.循环执行(窗口, 1000, lambda: print("循环执行")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：每半秒刷新一次 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("任务编号:", 父窗口模块.循环执行(窗口, 500, lambda: print("刷新")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：字符串数字也可以作为间隔 =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("任务编号:", 父窗口模块.循环执行(窗口, "1000", lambda: print("执行")))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，间隔为0会返回 None =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.循环执行(窗口, 0, lambda: None))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，回调函数不是函数会返回 None =====")
    窗口 = 父窗口模块.创建("测试", "400x300")
    print("结果:", 父窗口模块.循环执行(窗口, 1000, "不是函数"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例6：应用场景-定时刷新任务进度 =====")
    窗口 = 父窗口模块.创建("任务进度", "420x260")
    print("任务编号:", 父窗口模块.循环执行(窗口, 1000, lambda: print("检查任务进度")))
    if 窗口:
        窗口.destroy()
