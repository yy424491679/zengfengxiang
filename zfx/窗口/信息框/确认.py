from __future__ import annotations

from tkinter import messagebox


def 确认(标题: str = "确认", 内容: str = "") -> bool:
    """弹出确认信息框，让用户选择确定或取消。

    功能说明:
        这个函数用于让用户确认某个操作是否继续。
        用户点击确定时返回 True。
        用户点击取消或关闭弹窗时返回 False。
        常用于删除、清空、覆盖保存等有风险的操作前。

    Args:
        标题 (str): 信息框标题。 默认值为 '确认'。
        内容 (str): 信息框正文内容。 默认值为 ''。

    Returns:
        bool: 用户确认返回 True。用户取消或失败返回 False。
    """
    try:
        return bool(messagebox.askokcancel(str(标题), str(内容)))
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 下拉框 as 下拉框模块, 信息框 as 信息框模块, 列表框 as 列表框模块, 复选框 as 复选框模块, 多行文本框 as 多行文本框模块, 子窗口 as 子窗口模块, 按钮 as 按钮模块, 控件 as 控件模块, 文件 as 文件模块, 标签 as 标签模块, 父窗口 as 父窗口模块, 目录 as 目录模块, 输入框 as 输入框模块
    print("===== 示例1：普通确认框 =====")
    print("结果:", 信息框模块.确认("确认", "是否继续？"))

    print("\n===== 示例2：删除前确认 =====")
    print("结果:", 信息框模块.确认("删除确认", "确定删除这条记录吗？"))

    print("\n===== 示例3：标题为空 =====")
    print("结果:", 信息框模块.确认("", "是否继续？"))

    print("\n===== 示例4：内容为空 =====")
    print("结果:", 信息框模块.确认("确认", ""))

    print("\n===== 示例5：传入非字符串也会转成文本 =====")
    print("结果:", 信息框模块.确认("确认数量", 123))

    print("\n===== 示例6：应用场景-清空文件前二次确认 =====")
    if 信息框模块.确认("清空确认", "确定要清空结果文件吗？"):
        print("用户选择了确定")
    else:
        print("用户选择了取消")
