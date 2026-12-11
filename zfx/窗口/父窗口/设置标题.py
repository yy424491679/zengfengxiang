from __future__ import annotations

from typing import Any


def 设置标题(窗口对象: Any, 标题: str) -> bool:
    """设置窗口顶部显示的标题文字。

    功能说明:
        这个函数用于修改窗口标题。
        可以在父窗口.创建后调用，也可以在程序运行过程中动态修改。
        标题会显示在窗口顶部标题栏。
        窗口对象无效或标题不是字符串时返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 要设置标题的窗口对象。
        标题 (str): 新的窗口标题。

    Returns:
        bool: 设置成功返回 True。失败时返回 False。
    """
    try:
        if not isinstance(标题, str):
            return False
        窗口对象.title(标题)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块
    print("===== 示例1：设置普通标题 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置标题(窗口, "我的工具"))
    窗口.destroy()

    print("\n===== 示例2：设置中文标题 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置标题(窗口, "账号处理工具"))
    窗口.destroy()

    print("\n===== 示例3：设置空标题 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置标题(窗口, ""))
    窗口.destroy()

    print("\n===== 示例4：标题不是字符串 =====")
    窗口 = 父窗口模块.创建()
    print("结果:", 父窗口模块.设置标题(窗口, 123))
    窗口.destroy()

    print("\n===== 示例5：窗口对象无效 =====")
    print("结果:", 父窗口模块.设置标题(None, "标题"))

    print("\n===== 示例6：应用场景-运行中修改状态标题 =====")
    窗口 = 父窗口模块.创建("等待中", "300x180")
    print("结果:", 父窗口模块.设置标题(窗口, "任务运行中"))
    窗口.destroy()
