from __future__ import annotations

from typing import Any


def 停止循环执行(子窗口对象: Any, 任务编号: Any) -> bool:
    """停止 子窗口.循环执行 创建的循环任务。

    参数
        子窗口对象: 子窗口.创建() 返回的窗口对象。
        任务编号: 子窗口.循环执行() 返回的任务编号。

    返回值
        停止成功返回 True；失败时返回 False。
    """
    try:
        编号 = str(任务编号)
        任务表 = getattr(子窗口对象, "_zfx_子窗口循环任务表", None)
        if isinstance(任务表, dict) and 编号 in 任务表:
            任务状态 = 任务表.pop(编号)
            任务状态["是否继续"] = False
            当前任务编号 = 任务状态.get("当前任务编号")
            if 当前任务编号:
                子窗口对象.after_cancel(当前任务编号)
            return True

        子窗口对象.after_cancel(编号)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 子窗口 as 子窗口模块, 父窗口 as 父窗口模块

    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    任务编号 = 子窗口模块.循环执行(窗口, 1000, lambda: print("循环执行"))
    print("停止结果:", 子窗口模块.停止循环执行(窗口, 任务编号))
    if 父窗口:
        父窗口.destroy()
