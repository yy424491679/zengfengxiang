from __future__ import annotations

from typing import Any


def 设置内容(输入框对象: Any, 内容: Any, *, 是否清空原内容: bool = True) -> bool:
    """设置单行输入框中的文字。

    功能说明:
        这个函数用于向输入框写入内容。
        默认会先清空原内容，再写入新内容。
        如果 是否清空原内容=False，会把新内容追加到末尾。
        如果输入框当前是禁用或只读状态，也会临时启用后写入，写完再恢复原状态。
        输入框对象无效或写入失败时返回 False。

    Args:
        输入框对象 (tk.Entry): 输入框.添加() 返回的输入框控件对象。
        内容 (Any): 要写入输入框的内容，会自动转成字符串。
        是否清空原内容 (bool): 是否先清空原内容，默认 True。

    Returns:
        bool: 设置成功返回 True。失败时返回 False。
    """
    原状态 = None
    try:
        原状态 = str(输入框对象.cget("state"))
        if 原状态 in ("disabled", "readonly"):
            输入框对象.configure(state="normal")
        if 是否清空原内容:
            输入框对象.delete(0, "end")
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
    from zfx.窗口 import 下拉框 as 下拉框模块, 信息框 as 信息框模块, 列表框 as 列表框模块, 复选框 as 复选框模块, 多行文本框 as 多行文本框模块, 子窗口 as 子窗口模块, 按钮 as 按钮模块, 控件 as 控件模块, 文件 as 文件模块, 标签 as 标签模块, 父窗口 as 父窗口模块, 目录 as 目录模块, 输入框 as 输入框模块
    print("===== 示例1：设置普通内容 =====")
    窗口 = 父窗口模块.创建()
    输入框 = 输入框模块.添加(窗口)
    print("结果:", 输入框模块.设置内容(输入框, "abc"), 输入框模块.取内容(输入框))
    窗口.destroy()

    print("\n===== 示例2：替换原内容 =====")
    窗口 = 父窗口模块.创建()
    输入框 = 输入框模块.添加(窗口, "旧内容")
    输入框模块.设置内容(输入框, "新内容")
    print("结果:", 输入框模块.取内容(输入框))
    窗口.destroy()

    print("\n===== 示例3：追加内容 =====")
    窗口 = 父窗口模块.创建()
    输入框 = 输入框模块.添加(窗口, "A")
    输入框模块.设置内容(输入框, "B", 是否清空原内容=False)
    print("结果:", 输入框模块.取内容(输入框))
    窗口.destroy()

    print("\n===== 示例4：设置数字内容 =====")
    窗口 = 父窗口模块.创建()
    输入框 = 输入框模块.添加(窗口)
    输入框模块.设置内容(输入框, 123)
    print("结果:", 输入框模块.取内容(输入框))
    窗口.destroy()

    print("\n===== 示例5：输入框对象无效 =====")
    print("结果:", 输入框模块.设置内容(None, "内容"))

    print("\n===== 示例6：应用场景-文件模块.选择后回填路径 =====")
    窗口 = 父窗口模块.创建()
    输入框 = 输入框模块.添加(窗口)
    输入框模块.设置内容(输入框, "C:\\data\\input.txt")
    print("路径:", 输入框模块.取内容(输入框))
    窗口.destroy()
