from __future__ import annotations

from tkinter import messagebox


def 警告(标题: str = "警告", 内容: str = "") -> bool:
    """弹出一个警告信息框。

    功能说明:
        这个函数用于向用户显示警告信息。
        常用于参数不完整、操作有风险、需要注意等场景。
        内部使用 Python 自带 tkinter.messagebox。
        弹出成功返回 True，失败返回 False。

    Args:
        标题 (str): 信息框标题。 默认值为 '警告'。
        内容 (str): 信息框正文内容。 默认值为 ''。

    Returns:
        bool: 弹出成功返回 True。失败时返回 False。
    """
    try:
        messagebox.showwarning(str(标题), str(内容))
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 下拉框 as 下拉框模块, 信息框 as 信息框模块, 列表框 as 列表框模块, 复选框 as 复选框模块, 多行文本框 as 多行文本框模块, 子窗口 as 子窗口模块, 按钮 as 按钮模块, 控件 as 控件模块, 文件 as 文件模块, 标签 as 标签模块, 父窗口 as 父窗口模块, 目录 as 目录模块, 输入框 as 输入框模块
    print("===== 示例1：弹出普通警告 =====")
    print("结果:", 信息框模块.警告("警告", "请检查输入内容"))

    print("\n===== 示例2：提示操作风险 =====")
    print("结果:", 信息框模块.警告("风险提示", "删除后无法恢复"))

    print("\n===== 示例3：标题为空 =====")
    print("结果:", 信息框模块.警告("", "这是警告内容"))

    print("\n===== 示例4：内容为空 =====")
    print("结果:", 信息框模块.警告("警告", ""))

    print("\n===== 示例5：传入非字符串也会转成文本 =====")
    print("结果:", 信息框模块.警告("数量异常", 123))

    print("\n===== 示例6：应用场景-提醒用户选择文件 =====")
    print("结果:", 信息框模块.警告("缺少文件", "请先选择要处理的文件。"))
