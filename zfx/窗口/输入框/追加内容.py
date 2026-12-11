from __future__ import annotations

from typing import Any


def 追加内容(输入框对象: Any, 内容: Any) -> bool:
    """在输入框现有内容末尾追加新内容。

    功能说明:
        在输入框现有内容末尾追加新内容，适合拼接路径、补充关键词、自动补全文字。

    Args:
        输入框对象 (tk.Entry): 由 输入框.添加() 创建出来的输入框对象。
        内容 (Any): 要追加的内容，会自动转成字符串。

    Returns:
        bool: 追加成功返回 True，失败返回 False。
    """
    原状态 = None
    try:
        原状态 = str(输入框对象.cget("state"))
        if 原状态 in ("disabled", "readonly"):
            输入框对象.configure(state="normal")
        输入框对象.insert("end", str(内容))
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

    # ===== 示例1：追加普通内容 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    输入框 = 输入框模块.添加(窗口, "A")
    输入框模块.追加内容(输入框, "B")
    print("内容:", 输入框模块.取内容(输入框))
    窗口.destroy()

    # ===== 示例2：向空输入框追加内容 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    输入框 = 输入框模块.添加(窗口)
    输入框模块.追加内容(输入框, "新内容")
    print("内容:", 输入框模块.取内容(输入框))
    窗口.destroy()

    # ===== 示例3：追加数字内容 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    输入框 = 输入框模块.添加(窗口, "编号:")
    输入框模块.追加内容(输入框, 1001)
    print("内容:", 输入框模块.取内容(输入框))
    窗口.destroy()

    # ===== 示例4：向只读输入框追加内容 =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    输入框 = 输入框模块.添加(窗口, "路径:")
    输入框模块.设置只读(输入框)
    print("结果:", 输入框模块.追加内容(输入框, r"C:\data.txt"))
    窗口.destroy()

    # ===== 示例5：异常情况，输入框对象无效返回 False =====
    print("结果:", 输入框模块.追加内容(None, "内容"))

    # ===== 示例6：应用场景-自动给路径追加文件名 =====
    窗口 = 父窗口模块.创建("路径", "360x220")
    输入框 = 输入框模块.添加(窗口, r"C:\data")
    输入框模块.追加内容(输入框, r"\result.txt")
    print("路径:", 输入框模块.取内容(输入框))
    窗口.destroy()
