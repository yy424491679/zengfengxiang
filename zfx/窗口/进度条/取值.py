from __future__ import annotations

from typing import Any, Optional, Union


def 取值(进度条对象: Any) -> Optional[Union[int, float]]:
    """获取进度条当前值。

    功能说明:
        这个函数用于读取进度条当前进度值。
        适合判断任务已经处理到哪里。
        读取失败时返回 None。

    Args:
        进度条对象 (ttk.Progressbar): 进度条.添加() 返回的进度条对象。

    Returns:
        int | float | None: 成功时返回当前值。失败时返回 None。
    """
    try:
        值 = float(进度条对象.cget("value"))
        return int(值) if 值.is_integer() else 值
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块, 进度条 as 进度条模块

    print("===== 示例1：读取默认进度值 =====")
    窗口 = 父窗口模块.创建("示例1", "360x220")
    进度条 = 进度条模块.添加(窗口)
    print("结果:", 进度条模块.取值(进度条))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：读取指定进度值 =====")
    窗口 = 父窗口模块.创建("示例2", "360x220")
    进度条 = 进度条模块.添加(窗口, 当前值=45)
    print("结果:", 进度条模块.取值(进度条))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：设置值后再读取 =====")
    窗口 = 父窗口模块.创建("示例3", "360x220")
    进度条 = 进度条模块.添加(窗口)
    进度条模块.设置值(进度条, 80)
    print("结果:", 进度条模块.取值(进度条))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：读取循环模式进度条的值 =====")
    窗口 = 父窗口模块.创建("示例4", "360x220")
    进度条 = 进度条模块.添加(窗口, 模式="循环")
    print("结果:", 进度条模块.取值(进度条))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：进度条对象无效 =====")
    print("结果:", 进度条模块.取值(None))

    print("\n===== 示例6：应用场景-读取当前导出进度 =====")
    窗口 = 父窗口模块.创建("示例6", "360x220")
    进度条 = 进度条模块.添加(窗口, 最大值=200, 当前值=120)
    print("当前进度:", 进度条模块.取值(进度条))
    if 窗口:
        窗口.destroy()

