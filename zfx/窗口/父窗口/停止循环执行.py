from __future__ import annotations

from typing import Any


def 停止循环执行(窗口对象: Any, 任务编号: Any) -> bool:
    """取消指定的循环任务。

    功能说明:
        取消指定的循环任务，让窗口停止重复执行这个回调。请使用创建任务时返回的编号。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。
        任务编号 (Any): 父窗口.循环执行() 返回的任务编号。

    Returns:
        bool: 停止成功返回 True。失败时返回 False。
    """
    try:
        编号 = str(任务编号)
        任务表 = getattr(窗口对象, "_zfx_父窗口循环任务表", None)
        if isinstance(任务表, dict) and 编号 in 任务表:
            任务状态 = 任务表.pop(编号)
            任务状态["是否继续"] = False
            当前任务编号 = 任务状态.get("当前任务编号")
            if 当前任务编号:
                窗口对象.after_cancel(当前任务编号)
            return True

        窗口对象.after_cancel(编号)
        return True
    except Exception:
        return False



if __name__ == "__main__":
    import tkinter as tk
    from zfx.窗口 import 父窗口

    # 示例1：创建任务并在第一次执行前取消
    窗口 = tk.Tcl()  # 使用 Tk 的计时器即可，无需打开图形窗口。
    编号 = 父窗口.循环执行(窗口, 1000, lambda: print("刷新"))
    print("已停止：", 停止循环执行(窗口, 编号))

    # 示例2：两个任务分别管理
    任务甲 = 父窗口.循环执行(窗口, 500, lambda: print("读取"))
    任务乙 = 父窗口.循环执行(窗口, 1000, lambda: print("保存"))
    print(停止循环执行(窗口, 任务甲))
    print(停止循环执行(窗口, 任务乙))

    # 示例3：取消一次性延时回调
    延时编号 = 窗口.after(1000, lambda: print("提醒"))
    print(停止循环执行(窗口, 延时编号))

    # 示例4：空编号无法标识任务
    print(停止循环执行(窗口, ""))

    # 示例5：误传窗口时检查失败结果
    print(停止循环执行(None, "after#0"))

    # 示例6：应用场景，关闭监控页面前清理仍在等待的任务
    任务表 = {}
    for 名称, 间隔 in [("刷新库存", 2000), ("刷新订单", 3000)]:
        任务表[名称] = 父窗口.循环执行(窗口, 间隔, lambda 功能=名称: print(功能))
    for 名称, 任务编号 in 任务表.items():
        print(名称, "清理成功" if 停止循环执行(窗口, 任务编号) else "清理失败")
