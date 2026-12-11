from __future__ import annotations

from tkinter import messagebox
from typing import Optional


def 询问是或否(标题: str = "询问", 内容: str = "") -> Optional[bool]:
    """弹出是或否信息框，让用户选择“是”或“否”。

    功能说明:
        这个函数用于询问用户一个是或否的问题。
        用户点击“是”时返回 True。
        用户点击“否”时返回 False。
        弹窗失败时返回 None。

    Args:
        标题 (str): 信息框标题。 默认值为 '询问'。
        内容 (str): 信息框正文内容。 默认值为 ''。

    Returns:
        bool | None: 用户选择是返回 True。选择否返回 False。失败返回 None。
    """
    try:
        return bool(messagebox.askyesno(str(标题), str(内容)))
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 信息框 as 信息框模块

    print("===== 示例1：普通是或否询问 =====")
    print("结果:", 信息框模块.询问是或否("询问", "是否继续？"))

    print("\n===== 示例2：保存前询问 =====")
    print("结果:", 信息框模块.询问是或否("保存", "是否保存当前内容？"))

    print("\n===== 示例3：标题为空 =====")
    print("结果:", 信息框模块.询问是或否("", "是否继续？"))

    print("\n===== 示例4：内容为空 =====")
    print("结果:", 信息框模块.询问是或否("询问", ""))

    print("\n===== 示例5：传入非字符串也会转成文本 =====")
    print("结果:", 信息框模块.询问是或否("编号", 123))

    print("\n===== 示例6：应用场景-确认是否开启高级模式 =====")
    if 信息框模块.询问是或否("高级模式", "是否开启高级模式？"):
        print("开启高级模式")
    else:
        print("保持普通模式")
