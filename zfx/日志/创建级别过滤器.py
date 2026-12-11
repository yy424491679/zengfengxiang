"""将指定范围的日志分配给某个输出端。"""

import logging


def 创建级别过滤器(最低级别: str | int = "DEBUG", 最高级别: str | int | None = None) -> logging.Filter:
    """让一个输出端只接收最低和最高级别之间的消息，包含两个边界。

    功能说明:
        接受数字、标准英文级别或中文的调试、信息、警告、错误、严重，最高级别默认不限。
        将返回值传给 handler.addFilter，可把低级别和高级别消息分别写入不同文件。
        记录器和输出端自身的最低级别应允许这些消息通过。

    Args:
        最低级别 (str | int): 允许输出的最低严重程度，包含该级别。
        最高级别 (str | int | None): 允许输出的最高严重程度，包含该级别；None 不设上限。

    Returns:
        logging.Filter: 仅放行指定严重程度范围内记录的过滤器。

    Raises:
        ValueError: 级别无法识别，或最高级别低于最低级别。
    """
    对照 = {"未设置": "NOTSET", "调试": "DEBUG", "信息": "INFO", "警告": "WARNING",
          "错误": "ERROR", "严重": "CRITICAL"}

    def 转数字(值):
        if isinstance(值, int) and not isinstance(值, bool):
            return 值
        if isinstance(值, str):
            名称 = 值.strip().upper()
            得分 = logging.getLevelName(对照.get(名称, 名称))
            if isinstance(得分, int):
                return 得分
        raise ValueError(f"不能识别的日志级别 {值!r}")

    下限 = 转数字(最低级别)
    上限 = None if 最高级别 is None else 转数字(最高级别)
    if 上限 is not None and 下限 > 上限:
        raise ValueError("最高级别不能低于最低级别")

    class 范围过滤器(logging.Filter):
        def filter(self, record: logging.LogRecord) -> bool:
            return record.levelno >= 下限 and (上限 is None or record.levelno <= 上限)

    return 范围过滤器()


if __name__ == "__main__":
    警告记录 = logging.makeLogRecord({"levelno": logging.WARNING})

    # 示例1：默认包含调试及以上级别。
    print(创建级别过滤器().filter(警告记录))

    # 示例2：只关心错误及以上的消息。
    print(创建级别过滤器("错误").filter(警告记录))

    # 示例3：上下限相同可单独挑出警告。
    print(创建级别过滤器("warning", "警告").filter(警告记录))

    # 示例4：也可用数字进行精确比较。
    print(创建级别过滤器(20, 29).filter(警告记录))

    # 示例5：写反上下限会报告错误。
    try:
        创建级别过滤器("ERROR", "DEBUG")
    except ValueError as 错误:
        print(错误)

    # 示例6：两个输出端分别处理日常消息和异常消息。
    import io

    服务 = logging.Logger("巡检", logging.DEBUG)
    日常 = io.StringIO()
    告警 = io.StringIO()
    for 流, 筛选 in [(日常, 创建级别过滤器("调试", "警告")), (告警, 创建级别过滤器("错误"))]:
        输出 = logging.StreamHandler(流)
        输出.addFilter(筛选)
        服务.addHandler(输出)
    服务.info("开始检查")
    服务.error("磁盘空间不足")
    print("普通记录", 日常.getvalue().strip(), "告警记录", 告警.getvalue().strip())
