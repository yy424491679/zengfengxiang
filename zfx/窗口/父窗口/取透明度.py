from __future__ import annotations

from typing import Any, Optional


def 取透明度(窗口对象: Any) -> Optional[float]:
    """获取父窗口当前透明度。

    功能说明:
        这个函数用于读取父窗口当前的透明度。
        返回值通常是 0 到 1 之间的小数。
        1 表示完全不透明，0 表示完全透明。
        窗口对象无效或读取失败时返回 None。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        float | None: 成功时返回透明度小数。失败时返回 None。
    """
    try:
        return float(窗口对象.attributes("-alpha"))
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：读取默认透明度 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.取透明度(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：设置透明度后读取 =====")
    窗口 = 父窗口模块.创建()
    父窗口模块.设置透明度(窗口, 0.8)
    print("结果:", 父窗口模块.取透明度(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：恢复不透明后读取 =====")
    窗口 = 父窗口模块.创建()
    父窗口模块.设置透明度(窗口, 1)
    print("结果:", 父窗口模块.取透明度(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，透明度为0也可以读取 =====")
    窗口 = 父窗口模块.创建()
    父窗口模块.设置透明度(窗口, 0)
    print("结果:", 父窗口模块.取透明度(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 None =====")
    print("结果:", 父窗口模块.取透明度(None))

    print("\n===== 示例6：应用场景-透明度低于0.5时恢复清晰显示 =====")
    窗口 = 父窗口模块.创建("透明度判断", "400x300")
    父窗口模块.设置透明度(窗口, 0.4)
    当前透明度 = 父窗口模块.取透明度(窗口)
    if 当前透明度 is not None and 当前透明度 < 0.5:
        父窗口模块.设置透明度(窗口, 1)
        print("已经恢复不透明")
    if 窗口:
        窗口.destroy()
