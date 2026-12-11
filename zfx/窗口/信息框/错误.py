from __future__ import annotations

from tkinter import messagebox


def 错误(标题: str = "错误", 内容: str = "") -> bool:
    """弹出一个错误信息框。

    功能说明:
        这个函数用于向用户显示错误信息。
        常用于任务失败、文件读取失败、网络异常等场景。
        内部使用 Python 自带 tkinter.messagebox。
        弹出成功返回 True，失败返回 False。

    Args:
        标题 (str): 信息框标题。 默认值为 '错误'。
        内容 (str): 信息框正文内容。 默认值为 ''。

    Returns:
        bool: 弹出成功返回 True。失败时返回 False。
    """
    try:
        messagebox.showerror(str(标题), str(内容))
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 下拉框 as 下拉框模块, 信息框 as 信息框模块, 列表框 as 列表框模块, 复选框 as 复选框模块, 多行文本框 as 多行文本框模块, 子窗口 as 子窗口模块, 按钮 as 按钮模块, 控件 as 控件模块, 文件 as 文件模块, 标签 as 标签模块, 父窗口 as 父窗口模块, 目录 as 目录模块, 输入框 as 输入框模块
    print("===== 示例1：弹出普通错误 =====")
    print("结果:", 信息框模块.错误("错误", "操作失败"))

    print("\n===== 示例2：文件读取失败错误 =====")
    print("结果:", 信息框模块.错误("读取失败", "无法打开指定文件"))

    print("\n===== 示例3：标题为空 =====")
    print("结果:", 信息框模块.错误("", "这是错误内容"))

    print("\n===== 示例4：内容为空 =====")
    print("结果:", 信息框模块.错误("错误", ""))

    print("\n===== 示例5：传入非字符串也会转成文本 =====")
    print("结果:", 信息框模块.错误("错误代码", 500))

    print("\n===== 示例6：应用场景-任务异常时提示用户 =====")
    print("结果:", 信息框模块.错误("任务失败", "账号处理过程中发生异常。"))
