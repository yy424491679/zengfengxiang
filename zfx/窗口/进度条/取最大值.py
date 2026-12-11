from __future__ import annotations

from typing import Any, Optional, Union


def 取最大值(进度条对象: Any) -> Optional[Union[int, float]]:
    """获取进度条最大值。

    功能说明:
        这个函数用于读取进度条的最大值。
        适合判断总任务量或总进度上限。
        读取失败时返回 None。

    Args:
        进度条对象 (ttk.Progressbar): 进度条.添加() 返回的进度条对象。

    Returns:
        int | float | None: 成功时返回最大值。失败时返回 None。
    """
    try:
        值 = float(进度条对象.cget("maximum"))
        return int(值) if 值.is_integer() else 值
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块, 进度条 as 进度条模块

    print("===== 示例1：读取默认最大值 =====")
    窗口 = 父窗口模块.创建("示例1", "360x220")
    进度条 = 进度条模块.添加(窗口)
    print("结果:", 进度条模块.取最大值(进度条))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：读取指定最大值 =====")
    窗口 = 父窗口模块.创建("示例2", "360x220")
    进度条 = 进度条模块.添加(窗口, 最大值=500)
    print("结果:", 进度条模块.取最大值(进度条))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：设置最大值后再读取 =====")
    窗口 = 父窗口模块.创建("示例3", "360x220")
    进度条 = 进度条模块.添加(窗口)
    进度条模块.设置最大值(进度条, 300)
    print("结果:", 进度条模块.取最大值(进度条))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：循环模式也可以读取最大值 =====")
    窗口 = 父窗口模块.创建("示例4", "360x220")
    进度条 = 进度条模块.添加(窗口, 模式="循环")
    print("结果:", 进度条模块.取最大值(进度条))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：进度条对象无效 =====")
    print("结果:", 进度条模块.取最大值(None))

    print("\n===== 示例6：应用场景-读取总任务数上限 =====")
    窗口 = 父窗口模块.创建("示例6", "360x220")
    进度条 = 进度条模块.添加(窗口, 最大值=1000)
    print("总任务量:", 进度条模块.取最大值(进度条))
    if 窗口:
        窗口.destroy()

