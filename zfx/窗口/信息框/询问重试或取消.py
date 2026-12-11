from __future__ import annotations

from tkinter import messagebox


def 询问重试或取消(标题: str = "重试", 内容: str = "") -> bool:
    """弹出重试或取消信息框，让用户选择是否重新尝试。

    功能说明:
        这个函数用于操作失败后询问用户是否重试。
        用户点击“重试”时返回 True。
        用户点击“取消”或关闭弹窗时返回 False。
        常用于下载失败、连接失败、读取失败等场景。

    Args:
        标题 (str): 信息框标题。 默认值为 '重试'。
        内容 (str): 信息框正文内容。 默认值为 ''。

    Returns:
        bool: 用户选择重试返回 True。选择取消或失败返回 False。
    """
    try:
        return bool(messagebox.askretrycancel(str(标题), str(内容)))
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 信息框 as 信息框模块

    print("===== 示例1：普通重试询问 =====")
    print("结果:", 信息框模块.询问重试或取消("重试", "操作失败，是否重试？"))

    print("\n===== 示例2：网络失败后询问 =====")
    print("结果:", 信息框模块.询问重试或取消("连接失败", "无法连接服务器，是否重试？"))

    print("\n===== 示例3：标题为空 =====")
    print("结果:", 信息框模块.询问重试或取消("", "是否重试？"))

    print("\n===== 示例4：内容为空 =====")
    print("结果:", 信息框模块.询问重试或取消("重试", ""))

    print("\n===== 示例5：传入非字符串也会转成文本 =====")
    print("结果:", 信息框模块.询问重试或取消("错误代码", 500))

    print("\n===== 示例6：应用场景-读取文件失败后决定是否重试 =====")
    if 信息框模块.询问重试或取消("读取失败", "文件读取失败，是否再试一次？"):
        print("重新读取文件")
    else:
        print("取消读取")
