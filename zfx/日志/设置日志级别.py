"""在运行过程中调整记录器或单个输出的阈值。"""

import logging


def 设置日志级别(对象: logging.Logger | logging.Handler, 级别: str | int) -> None:
    """指定记录器或其中一个输出至少接收哪种严重程度的日志。

    功能说明:
        可用 调试、信息、警告、错误、严重，也可用 DEBUG、INFO 等标准名称或数字。
        消息要同时通过记录器和目标输出的级别，才能显示或写入。
        普通输出的 NOTSET 表示放行；具名记录器的 NOTSET 表示向上级继承有效级别。

    Args:
        对象 (logging.Logger | logging.Handler): 要调整最低输出级别的记录器或单个输出处理器。
        级别 (str | int): 日志严重程度，例如“信息”、WARNING 或对应的整数。

    Returns:
        None: 修改目标的最低级别。

    Raises:
        ValueError: 对象不是具名记录器或处理器，或级别不是已注册的名称或非负整数。
    """
    if not isinstance(对象, (logging.Logger, logging.Handler)) or 对象 is logging.getLogger():
        raise ValueError("对象应为具名的 logging.Logger 或一个 logging.Handler")
    if isinstance(级别, str):
        中文级别 = {"调试": "DEBUG", "信息": "INFO", "警告": "WARNING", "错误": "ERROR", "严重": "CRITICAL", "未设置": "NOTSET"}
        级别 = 中文级别.get(级别, 级别.upper())
        级别 = logging.getLevelName(级别)
    if type(级别) is not int or 级别 < 0:
        raise ValueError("级别应为 DEBUG、INFO、WARNING、ERROR、CRITICAL 等名称或非负整数")
    对象.setLevel(级别)
    if isinstance(对象, logging.Logger):
        # 手工实例化的 Logger 不在管理器注册表中，setLevel 不会清除它自己的级别缓存。
        对象._cache.clear()


if __name__ == "__main__":
    from io import StringIO

    任务 = logging.Logger("导入作业")
    屏幕 = logging.StreamHandler()
    任务.addHandler(屏幕)
    # 示例1：放行普通进度信息。
    设置日志级别(任务, "信息")
    任务.info("导入开始")
    # 示例2：临时查看调试细节。
    设置日志级别(任务, "debug")
    任务.debug("当前偏移量为 0")
    # 示例3：只提高屏幕的显示门槛。
    设置日志级别(屏幕, "WARNING")
    任务.info("这条进度不会显示在屏幕上")
    # 示例4：使用标准库级别常量。
    设置日志级别(屏幕, logging.NOTSET)
    任务.info("屏幕恢复显示")
    # 示例5：级别拼错会报错。
    try:
        设置日志级别(任务, "INF0")
    except ValueError as 异常:
        print(异常)
    # 示例6：一份详细记录与一份只保留错误的报告。
    错误报告 = StringIO()
    报告输出 = logging.StreamHandler(错误报告)
    设置日志级别(报告输出, "错误")
    任务.addHandler(报告输出)
    任务.info("已处理 98 行")
    任务.error("第 99 行日期无效")
    print(错误报告.getvalue())
