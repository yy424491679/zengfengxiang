from __future__ import annotations
from typing import Any, Callable


def _执行回调(回调函数: Callable[..., Any], 输入框对象: Any, 事件: Any) -> None:
    """按控件支持的参数形式调用绑定的函数。

    功能说明:
        执行控件绑定的回调，忽略回调的返回值。

    Args:
        回调函数 (Callable[..., Any]): 事件发生时要执行的 Python 函数。
        输入框对象 (tk.Entry): 读取当前文本的单行输入框。
        事件 (tk.Event): Tk 传入的事件对象，包含触发控件、按键或鼠标信息。

    Returns:
        None: 执行完回调后返回 None。

    Notes:
        依次尝试传入（文本，事件）、文本、事件和零参数。读取控件失败时使用空字符串。
    """
    try:
        内容 = 输入框对象.get()
    except Exception:
        内容 = ""
    try:
        回调函数(内容, 事件)
    except TypeError:
        try:
            回调函数(内容)
        except TypeError:
            try:
                回调函数(事件)
            except TypeError:
                回调函数()


if __name__ == "__main__":
    # 示例1：执行一次回调
    from unittest.mock import Mock
    输入框 = Mock()
    输入框.get.return_value = "小林"
    _执行回调(lambda *参数: print("收到事件", 参数), 输入框, "变化")

    # 示例2：记录是否触发
    记录 = []
    _执行回调(lambda *参数: 记录.append("已触发"), 输入框, "变化")
    print(记录)

    # 示例3：无参数的处理器
    _执行回调(lambda: print("已保存"), 输入框, "变化")

    # 示例4：无需返回值的回调
    print(_执行回调(lambda *参数: None, 输入框, "变化"))

    # 示例5：误传不可调用对象
    try:
        _执行回调(None, 输入框, "变化")
    except TypeError:
        print("需要传入函数")

    # 示例6：应用场景，统计按钮触发次数
    日志 = []
    for _ in range(3):
        _执行回调(lambda *参数: 日志.append("提交"), 输入框, "变化")
    print("提交次数", len(日志))
