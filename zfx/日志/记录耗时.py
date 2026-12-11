"""自动记录一段代码的运行时间与执行结果。"""

import logging
from collections.abc import Iterator
from contextlib import AbstractContextManager, contextmanager
from time import perf_counter


def 记录耗时(记录器: logging.Logger | logging.LoggerAdapter, 操作名称: str, *,
         级别: str | int = "INFO") -> AbstractContextManager[None]:
    """用 with 包住一次操作，离开时写一条含操作名称和耗时秒数的日志。

    功能说明:
        正常完成时按指定级别记录；异常退出时以 ERROR 记录耗时、原始堆栈，并重新抛出原异常。
        耗时使用单调计时器，不受系统时间校正影响。记录含“操作名称”和“耗时秒”两个 extra 字段，
        便于按操作统计平均耗时。普通文本格式也能从消息中直接读出耗时。

    Args:
        记录器 (logging.Logger | logging.LoggerAdapter): 接收本次操作的日志记录器。
        操作名称 (str): 计时日志里用于标识当前任务的名字。
        级别 (str | int): 日志严重程度，例如“信息”、WARNING 或对应的整数。

    Returns:
        AbstractContextManager[None]: 离开 with 时记录操作名称和耗时；代码块抛出的异常会继续传给调用方。

    Raises:
        TypeError: 进入 with 时传入了非日志记录器对象。
        ValueError: 进入 with 时操作名称为空或日志级别无效。
    """
    @contextmanager
    def 运行() -> Iterator[None]:
        nonlocal 级别
        if not isinstance(记录器, (logging.Logger, logging.LoggerAdapter)):
            raise TypeError("记录器需要是 logging.Logger 或 logging.LoggerAdapter")
        if not isinstance(操作名称, str) or not 操作名称.strip():
            raise ValueError("操作名称必须是非空字符串")
        if isinstance(级别, str):
            别名 = {"调试": "DEBUG", "信息": "INFO", "警告": "WARNING", "错误": "ERROR", "严重": "CRITICAL", "未设置": "NOTSET"}
            名称 = 别名.get(级别, 级别.upper())
            数值 = logging.getLevelName(名称)
            if not isinstance(数值, int):
                raise ValueError(f"未知日志级别 {级别!r}")
            级别 = 数值
        elif isinstance(级别, bool) or not isinstance(级别, int) or 级别 < 0:
            raise ValueError("级别必须是已注册的名称或非负整数")
        开始 = perf_counter()
        try:
            yield
        except BaseException as 原异常:
            秒数 = perf_counter() - 开始
            try:
                记录器.error("%s 失败，耗时 %.6f 秒", 操作名称, 秒数, exc_info=True,
                          extra={"操作名称": 操作名称, "耗时秒": 秒数})
            except Exception as 日志错误:
                # 例如队列满时，仍把业务异常交回调用者。
                if hasattr(原异常, "add_note"):
                    原异常.add_note(f"记录耗时日志失败：{日志错误}")
            raise
        else:
            秒数 = perf_counter() - 开始
            记录器.log(级别, "%s 完成，耗时 %.6f 秒", 操作名称, 秒数,
                     extra={"操作名称": 操作名称, "耗时秒": 秒数})

    return 运行()


if __name__ == "__main__":
    import sys

    日志 = logging.getLogger("计时")
    日志.setLevel(logging.DEBUG)
    日志.addHandler(logging.StreamHandler(sys.stdout))

    # 示例1：记录一次计算
    with 记录耗时(日志, "合计"):
        print(sum(range(1000)))

    # 示例2：记录空操作的计时开销
    with 记录耗时(日志, "空操作"):
        pass

    # 示例3：把开发细节设为调试级别
    with 记录耗时(日志, "拆分行", 级别="调试"):
        print("甲\n乙".splitlines())

    # 示例4：缺少操作名称
    try:
        with 记录耗时(日志, ""):
            pass
    except ValueError as 错误:
        print(错误)

    # 示例5：失败时仍可由业务层捕获原异常
    try:
        with 记录耗时(日志, "读编号"):
            int("缺失")
    except ValueError:
        print("转交人工核对")

    # 示例6：分别统计整批处理与各步骤耗时
    with 记录耗时(日志, "整理名单"):
        with 记录耗时(日志, "清洗"):
            名单 = [名称.strip() for 名称 in (" 小林", "小周 ", "小林")]
        with 记录耗时(日志, "去重"):
            print(list(dict.fromkeys(名单)))
