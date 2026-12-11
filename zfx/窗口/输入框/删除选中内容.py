from __future__ import annotations

from typing import Any


def 删除选中内容(输入框对象: Any) -> bool:
    """删除输入框里当前选中的文字。

    功能说明:
        删除输入框里当前选中的文字，适合实现删除选中片段、替换选中内容等功能。

    Args:
        输入框对象 (tk.Entry): 由 输入框.添加() 创建出来的输入框对象。

    Returns:
        bool: 删除成功返回 True。没有选中内容、控件无效或删除失败返回 False。
    """
    原状态 = None
    try:
        原状态 = str(输入框对象.cget("state"))
        if 原状态 in ("disabled", "readonly"):
            输入框对象.configure(state="normal")
        开始 = 输入框对象.index("sel.first")
        结束 = 输入框对象.index("sel.last")
        输入框对象.delete(开始, 结束)
        return True
    except Exception:
        return False
    finally:
        try:
            if 原状态 in ("disabled", "readonly"):
                输入框对象.configure(state=原状态)
        except Exception:
            pass


if __name__ == "__main__":
    from zfx.窗口 import 输入框 as 输入框模块, 父窗口 as 父窗口模块

    # ===== 示例1：删除选中的部分内容 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    输入框 = 输入框模块.添加(窗口, "abcdef")
    输入框.selection_range(1, 4)
    输入框模块.删除选中内容(输入框)
    print("内容:", 输入框模块.取内容(输入框))
    窗口.destroy()

    # ===== 示例2：没有选中内容返回 False =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    输入框 = 输入框模块.添加(窗口, "abcdef")
    print("结果:", 输入框模块.删除选中内容(输入框))
    窗口.destroy()

    # ===== 示例3：删除全部内容 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    输入框 = 输入框模块.添加(窗口, "abcdef")
    输入框模块.选中全部(输入框)
    输入框模块.删除选中内容(输入框)
    print("内容:", repr(输入框模块.取内容(输入框)))
    窗口.destroy()

    # ===== 示例4：只读输入框也可以由代码删除选中内容 =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    输入框 = 输入框模块.添加(窗口, "abcdef")
    输入框.selection_range(0, 3)
    输入框模块.设置只读(输入框)
    print("结果:", 输入框模块.删除选中内容(输入框))
    窗口.destroy()

    # ===== 示例5：异常情况，输入框对象无效返回 False =====
    print("结果:", 输入框模块.删除选中内容(None))

    # ===== 示例6：应用场景-删除用户选中的关键词 =====
    窗口 = 父窗口模块.创建("搜索", "320x220")
    输入框 = 输入框模块.添加(窗口, "python tkinter")
    输入框.selection_range(7, "end")
    输入框模块.删除选中内容(输入框)
    print("剩余关键词:", 输入框模块.取内容(输入框))
    窗口.destroy()
