from collections.abc import Callable
from threading import Thread
from typing import Any


def 启动线程(
    目标函数: Callable[..., Any],
    *参数,
    名称: str | None = None,
    守护: bool = False,
    关键字参数: dict | None = None,
) -> Thread:
    """启动一个线程来执行指定函数，并返回线程对象。

    功能说明:
        可用“等待线程结束”判断它是否已在预期时间内结束。

    Args:
        目标函数 (Callable[..., Any]): 线程需要执行的函数本身。
        *参数 (Any): 传给目标函数的位置参数，按调用顺序排列。
        名称 (str | None): 线程在日志里使用的名称。默认 None，让 Python 生成。
        守护 (bool): 默认 False。普通线程未结束时，程序会等待它。显式设置为 True 时，
            程序仅剩守护线程便可退出，所以这类线程的收尾工作可能被中断。
        关键字参数 (dict | None): 用字典传递目标函数的命名参数，例如 {"状态": "完成"}。
            函数会复制该字典，字典中引用的对象仍与调用方共享。

    Returns:
        Thread: 返回已经启动的 threading.Thread。目标函数可能在调用方拿到线程对象前就执行完毕。
        目标函数自己的异常在线程内报告。要在调用方读取结果或捕获任务异常，可用线程池提交任务。

    Raises:
        TypeError: 目标不可调用、名称或守护设置的类型错误、关键字参数格式错误时抛出 TypeError。
    """
    if not callable(目标函数):
        raise TypeError("目标函数必须可调用")
    if 名称 is not None and not isinstance(名称, str):
        raise TypeError("名称应为字符串或 None")
    if not isinstance(守护, bool):
        raise TypeError("守护应为布尔值")
    if 关键字参数 is not None and not isinstance(关键字参数, dict):
        raise TypeError("关键字参数应为字典或 None")
    命名参数 = {} if 关键字参数 is None else 关键字参数.copy()
    if any(not isinstance(键, str) for 键 in 命名参数):
        raise TypeError("关键字参数的键应为字符串")
    线程 = Thread(target=目标函数, args=参数, kwargs=命名参数, name=名称, daemon=守护)
    线程.start()
    return 线程


if __name__ == "__main__":
    from io import StringIO
    from threading import Event, current_thread

    print("示例1：启动普通工作线程")
    已开始 = Event()
    作业 = 启动线程(已开始.set)
    作业.join(timeout=2)
    print("已经执行", 已开始.is_set(), "守护", 作业.daemon)

    print("示例2：同时传递位置参数和命名参数")
    输出 = StringIO()
    作业 = 启动线程(print, "日报", 12, 关键字参数={"sep": " / ", "file": 输出})
    作业.join(timeout=2)
    print(输出.getvalue().strip())

    print("示例3：给日志使用的线程起名")
    来源 = []
    作业 = 启动线程(lambda: 来源.append(current_thread().name), 名称="月报生成")
    作业.join(timeout=2)
    print(来源)

    print("示例4：使用守护线程并主动通知其结束")
    停止 = Event()
    作业 = 启动线程(停止.wait, 2, 守护=True)
    停止.set()
    作业.join(timeout=3)
    print("是守护线程", 作业.daemon)

    print("示例5：关键字参数应当用字典传入")
    try:
        启动线程(print, 关键字参数=["sep", "/"])
    except TypeError as 错误:
        print(错误)

    print("示例6：应用场景：生成交接清单，保留业务字段“名称”")
    交接单 = {}

    def 生成交接单(*, 名称, 份数):
        交接单.update(名称=名称, 份数=份数)

    作业 = 启动线程(生成交接单, 名称="导出工作线程", 关键字参数={"名称": "晚班交接", "份数": 2})
    作业.join(timeout=2)
    print(作业.name, 交接单)
