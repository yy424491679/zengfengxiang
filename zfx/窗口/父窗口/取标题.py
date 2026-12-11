from __future__ import annotations

from typing import Any, Optional


def 取标题(窗口对象: Any) -> Optional[str]:
    """获取父窗口标题栏上的文字。

    功能说明:
        这个函数用于读取父窗口当前的标题。
        常用于判断窗口当前状态、记录窗口信息、调试界面标题等场景。
        读取成功返回字符串。
        窗口对象无效或读取失败时返回 None。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 父窗口.创建() 返回的窗口对象。

    Returns:
        str | None: 成功时返回窗口标题。失败时返回 None。
    """
    try:
        return str(窗口对象.title())
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：读取默认窗口标题 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.取标题(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：读取自定义标题 =====")
    窗口 = 父窗口模块.创建("我的工具", "400x300")
    print("结果:", 父窗口模块.取标题(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：修改标题后再读取 =====")
    窗口 = 父窗口模块.创建("旧标题", "400x300")
    父窗口模块.设置标题(窗口, "新标题")
    print("结果:", 父窗口模块.取标题(窗口))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：边界情况，空标题也会返回空字符串 =====")
    窗口 = 父窗口模块.创建("", "400x300")
    print("结果:", repr(父窗口模块.取标题(窗口)))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：异常情况，窗口对象无效会返回 None =====")
    print("结果:", 父窗口模块.取标题(None))

    print("\n===== 示例6：应用场景-根据窗口标题判断当前界面 =====")
    窗口 = 父窗口模块.创建("账号处理工具", "420x260")
    if 父窗口模块.取标题(窗口) == "账号处理工具":
        print("当前是账号处理工具界面")
    if 窗口:
        窗口.destroy()
