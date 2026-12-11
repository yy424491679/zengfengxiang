from __future__ import annotations

from typing import Any


def 删除范围内容(输入框对象: Any, 开始位置: int = 0, 结束位置: int | str = "end") -> bool:
    """删除输入框里指定范围的内容。

    功能说明:
        删除输入框里指定范围的内容，适合删除前几个字符、删除末尾内容或删除一段文本。

    Args:
        输入框对象 (tk.Entry): 由 输入框.添加() 创建出来的输入框对象。
        开始位置 (int): 从第几个字符开始删除，0 表示第一个字符。 默认值为 0。
        结束位置 (int | str): 删除到第几个字符结束，也可以写 "end" 表示末尾。 默认值为 'end'。

    Returns:
        bool: 删除成功返回 True，失败返回 False。
    """
    原状态 = None
    try:
        开始位置 = int(开始位置)
        if 开始位置 < 0:
            return False
        if isinstance(结束位置, int) and 结束位置 < 开始位置:
            return False
        原状态 = str(输入框对象.cget("state"))
        if 原状态 in ("disabled", "readonly"):
            输入框对象.configure(state="normal")
        输入框对象.delete(开始位置, 结束位置)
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

    # ===== 示例1：删除前 3 个字符 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    输入框 = 输入框模块.添加(窗口, "abcdef")
    输入框模块.删除范围内容(输入框, 0, 3)
    print("内容:", 输入框模块.取内容(输入框))
    窗口.destroy()

    # ===== 示例2：删除从第 2 个字符到末尾 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    输入框 = 输入框模块.添加(窗口, "abcdef")
    输入框模块.删除范围内容(输入框, 2, "end")
    print("内容:", 输入框模块.取内容(输入框))
    窗口.destroy()

    # ===== 示例3：删除中文内容的一部分 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    输入框 = 输入框模块.添加(窗口, "你好世界")
    输入框模块.删除范围内容(输入框, 0, 2)
    print("内容:", 输入框模块.取内容(输入框))
    窗口.destroy()

    # ===== 示例4：边界情况，开始位置小于 0 返回 False =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    输入框 = 输入框模块.添加(窗口, "abcdef")
    print("结果:", 输入框模块.删除范围内容(输入框, -1, 2))
    窗口.destroy()

    # ===== 示例5：异常情况，输入框对象无效返回 False =====
    print("结果:", 输入框模块.删除范围内容(None, 0, 2))

    # ===== 示例6：应用场景-删除用户输入路径前面的空白标记 =====
    窗口 = 父窗口模块.创建("路径", "360x220")
    输入框 = 输入框模块.添加(窗口, ">>C:\\data.txt")
    输入框模块.删除范围内容(输入框, 0, 2)
    print("路径:", 输入框模块.取内容(输入框))
    窗口.destroy()

