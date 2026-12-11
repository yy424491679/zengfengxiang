from __future__ import annotations

from typing import Any


def 关闭(窗口对象: Any) -> bool:
    """关闭并销毁指定窗口。

    功能说明:
        这个函数用于关闭一个已经创建的窗口。
        它封装的是 tkinter 的 destroy() 方法。
        常用于按钮点击后父窗口.关闭、任务完成后退出界面。
        关闭失败或窗口对象无效时返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 要关闭的窗口对象。

    Returns:
        bool: 关闭成功返回 True。失败时返回 False。
    """
    try:
        窗口对象.destroy()
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块
    print("===== 示例1：关闭普通窗口 =====")
    窗口 = 父窗口模块.创建("普通窗口", "300x180")
    print("结果:", 父窗口模块.关闭(窗口))

    print("\n===== 示例2：关闭固定大小窗口 =====")
    窗口 = 父窗口模块.创建("固定窗口", "300x180", 是否允许调整大小=False)
    print("结果:", 父窗口模块.关闭(窗口))

    print("\n===== 示例3：窗口对象为空 =====")
    print("结果:", 父窗口模块.关闭(None))

    print("\n===== 示例4：对象不是窗口 =====")
    print("结果:", 父窗口模块.关闭("不是窗口"))

    print("\n===== 示例5：重复关闭同一窗口 =====")
    窗口 = 父窗口模块.创建("重复关闭", "300x180")
    print("第一次:", 父窗口模块.关闭(窗口))
    print("第二次:", 父窗口模块.关闭(窗口))

    print("\n===== 示例6：应用场景-任务完成后关闭工具窗口 =====")
    窗口 = 父窗口模块.创建("任务工具", "320x200")
    print("关闭结果:", 父窗口模块.关闭(窗口))
