from __future__ import annotations

from typing import Any


def 居中(窗口对象: Any) -> bool:
    """把窗口移动到屏幕中央。

    功能说明:
        这个函数用于把已有窗口放到屏幕中间。
        会读取窗口当前宽高和屏幕宽高，然后计算居中位置。
        常用于父窗口.创建后，让窗口出现在用户更容易看到的位置。
        窗口对象无效或发生异常时返回 False。

    Args:
        窗口对象 (tk.Tk | tk.Toplevel): 要居中的窗口对象。

    Returns:
        bool: 居中成功返回 True。失败时返回 False。
    """
    try:
        窗口对象.update_idletasks()
        宽度 = 窗口对象.winfo_width()
        高度 = 窗口对象.winfo_height()
        if 宽度 <= 1:
            宽度 = 窗口对象.winfo_reqwidth()
        if 高度 <= 1:
            高度 = 窗口对象.winfo_reqheight()
        屏幕宽度 = 窗口对象.winfo_screenwidth()
        屏幕高度 = 窗口对象.winfo_screenheight()
        左侧位置 = max((屏幕宽度 - 宽度) // 2, 0)
        顶部位置 = max((屏幕高度 - 高度) // 2, 0)
        窗口对象.geometry(f"{宽度}x{高度}+{左侧位置}+{顶部位置}")
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块
    print("===== 示例1：居中普通窗口 =====")
    窗口 = 父窗口模块.创建("普通窗口", "300x200", 是否居中=False)
    print("结果:", 父窗口模块.居中(窗口))
    窗口.destroy()

    print("\n===== 示例2：居中较大窗口 =====")
    窗口 = 父窗口模块.创建("较大窗口", "600x400", 是否居中=False)
    print("结果:", 父窗口模块.居中(窗口))
    窗口.destroy()

    print("\n===== 示例3：居中固定大小窗口 =====")
    窗口 = 父窗口模块.创建("固定窗口", "400x260", 是否居中=False, 是否允许调整大小=False)
    print("结果:", 父窗口模块.居中(窗口))
    窗口.destroy()

    print("\n===== 示例4：窗口对象为空 =====")
    print("结果:", 父窗口模块.居中(None))

    print("\n===== 示例5：对象不是窗口 =====")
    print("结果:", 父窗口模块.居中("不是窗口"))

    print("\n===== 示例6：应用场景-修改大小后重新居中 =====")
    窗口 = 父窗口模块.创建("工具窗口", "300x200", 是否居中=False)
    窗口.geometry("500x300")
    print("结果:", 父窗口模块.居中(窗口))
    窗口.destroy()
