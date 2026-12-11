from __future__ import annotations

from typing import Any


def 清空(输入框对象: Any) -> bool:
    """清空输入框里的全部内容。

    功能说明:
        清空输入框里的全部内容，适合重置账号、密码、搜索词、路径等单行输入内容。

    Args:
        输入框对象 (tk.Entry): 由 输入框.添加() 创建出来的输入框对象。

    Returns:
        bool: 清空成功返回 True，失败返回 False。
    """
    原状态 = None
    try:
        原状态 = str(输入框对象.cget("state"))
        if 原状态 in ("disabled", "readonly"):
            输入框对象.configure(state="normal")
        输入框对象.delete(0, "end")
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

    # ===== 示例1：清空普通输入框 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    输入框 = 输入框模块.添加(窗口, "abc")
    print("结果:", 输入框模块.清空(输入框))
    print("内容:", repr(输入框模块.取内容(输入框)))
    窗口.destroy()

    # ===== 示例2：清空空输入框 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    输入框 = 输入框模块.添加(窗口)
    print("结果:", 输入框模块.清空(输入框))
    窗口.destroy()

    # ===== 示例3：清空中文内容 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    输入框 = 输入框模块.添加(窗口, "你好")
    输入框模块.清空(输入框)
    print("内容:", repr(输入框模块.取内容(输入框)))
    窗口.destroy()

    # ===== 示例4：清空禁用状态下的输入框 =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    输入框 = 输入框模块.添加(窗口, "不能编辑")
    输入框模块.禁用(输入框)
    print("结果:", 输入框模块.清空(输入框))
    窗口.destroy()

    # ===== 示例5：异常情况，输入框对象无效返回 False =====
    print("结果:", 输入框模块.清空(None))

    # ===== 示例6：应用场景-登录失败后清空密码框 =====
    窗口 = 父窗口模块.创建("登录", "320x220")
    密码框 = 输入框模块.添加(窗口, "123456", 是否密码框=True)
    登录失败 = True
    if 登录失败:
        输入框模块.清空(密码框)
    print("密码:", repr(输入框模块.取内容(密码框)))
    窗口.destroy()
