"""在指定代码段临时调整记录器级别。"""

import logging
from collections.abc import Iterator
from contextlib import AbstractContextManager, contextmanager


def 临时日志级别(记录器: logging.Logger | logging.LoggerAdapter, 级别: str | int) -> AbstractContextManager[None]:
    """在 with 块中临时改变一个记录器的最低日志级别，退出时恢复进入前设置的值。

    功能说明:
        可传“调试”、"DEBUG" 或非负整数；原来继承父记录器级别的，退出后仍然继承。
        即使代码块中途报错也会恢复。可以在同一个线程里嵌套使用。
        级别对共享这个记录器的所有线程生效；请勿让不同线程对同一个实例交叉调整级别。
        输出处理器仍有自己的级别限制。临时打开调试时也应把目标处理器设置到合适级别。

    Args:
        记录器 (logging.Logger | logging.LoggerAdapter): 接收本次操作的日志记录器。
        级别 (str | int): 日志严重程度，例如“信息”、WARNING 或对应的整数。

    Returns:
        AbstractContextManager[None]: 进入时使用指定级别，退出时恢复原级别。

    Raises:
        TypeError: 进入 with 时传入了非日志记录器对象。
        ValueError: 进入 with 时无法识别级别，或数值级别为负数。
    """
    @contextmanager
    def 运行() -> Iterator[None]:
        nonlocal 记录器, 级别
        while isinstance(记录器, logging.LoggerAdapter):
            记录器 = 记录器.logger
        if not isinstance(记录器, logging.Logger):
            raise TypeError("记录器需要是 logging.Logger 或 logging.LoggerAdapter")
        if isinstance(级别, str):
            别名 = {"调试": "DEBUG", "信息": "INFO", "警告": "WARNING", "错误": "ERROR", "严重": "CRITICAL", "未设置": "NOTSET"}
            级别 = 别名.get(级别, 级别.upper())
        elif isinstance(级别, bool) or not isinstance(级别, int) or 级别 < 0:
            raise ValueError("级别必须是已注册的名称或非负整数")
        原级别 = 记录器.level
        记录器.setLevel(级别)
        # 直接用 logging.Logger(...) 创建的实例不在管理器注册表中，标准库不会刷新它。
        记录器._cache.clear()
        try:
            yield
        finally:
            记录器.setLevel(原级别)
            记录器._cache.clear()

    return 运行()


if __name__ == "__main__":
    import sys

    日志 = logging.getLogger("级别示例")
    日志.setLevel(logging.WARNING)
    日志.addHandler(logging.StreamHandler(sys.stdout))

    # 示例1：只在代码段中显示调试消息
    with 临时日志级别(日志, "调试"):
        日志.debug("详细信息")

    # 示例2：使用数字级别
    with 临时日志级别(日志, logging.ERROR):
        print(日志.getEffectiveLevel())

    # 示例3：无效级别会报错
    try:
        with 临时日志级别(日志, "拼错的级别"):
            pass
    except ValueError as 错误:
        print(错误)

    # 示例4：业务异常后仍恢复
    try:
        with 临时日志级别(日志, "INFO"):
            raise RuntimeError("任务取消")
    except RuntimeError:
        print(logging.getLevelName(日志.level))

    # 示例5：也能调整适配器所使用的记录器
    包装 = logging.LoggerAdapter(日志, {})
    with 临时日志级别(包装, "信息"):
        包装.info("任务详情")

    # 示例6：批处理临时显示进度，单条问题记录再打开更详细的调试输出
    with 临时日志级别(日志, "信息"):
        for 编号 in range(3):
            日志.info("正在检查 %d", 编号)
            if 编号 == 1:
                with 临时日志级别(日志, "调试"):
                    日志.debug("发现一条需要核对的记录")
