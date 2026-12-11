"""设置每条普通文本日志的外观。"""

import logging
import time
from collections.abc import Mapping


def 创建文本格式器(
    格式: str = "%(asctime)s [%(levelname)s] %(name)s | %(message)s",
    *,
    时间格式: str | None = "%Y-%m-%d %H:%M:%S",
    使用UTC: bool = False,
    默认字段: Mapping[str, object] | None = None,
) -> logging.Formatter:
    """设置文本日志显示哪些内容、用什么时间格式以及是否采用 UTC。

    功能说明:
        格式采用标准 logging 的 %(字段名)s 占位符，message 表示已经拼好的消息。
        默认字段用于补齐 extra 未提供的值。输出端通过 setFormatter 使用返回值。

    Args:
        格式 (str): 日志模板，使用 %(message)s、%(name)s 等占位符。
        时间格式 (str | None): 传给 strftime 的日期时间格式，None 使用 logging 默认时间格式。
        使用UTC (bool): True 使用 UTC 时间，False 使用本机时区。
        默认字段 (Mapping[str, object] | None): 日志缺少同名附加属性时，格式器采用的备用值。

    Returns:
        logging.Formatter: 可通过 setFormatter 挂到标准处理器上的文本格式器。

    Raises:
        ValueError: 日志模板不符合标准 logging 的百分号占位格式。
    """
    格式器 = logging.Formatter(格式, 时间格式, defaults=dict(默认字段 or {}))
    if 使用UTC:
        格式器.converter = time.gmtime
    return 格式器


if __name__ == "__main__":
    记录 = logging.makeLogRecord({"name": "订单", "levelname": "INFO", "msg": "已保存 %d 条", "args": (3,)})

    # 示例1：使用默认的时间、级别、名称和消息。
    print(创建文本格式器().format(记录))

    # 示例2：调试时只看消息。
    print(创建文本格式器("%(message)s").format(记录))

    # 示例3：时间改用 UTC，方便对照不同地区机器的日志。
    print(创建文本格式器("%(asctime)s UTC %(message)s", 使用UTC=True).format(记录))

    # 示例4：用默认值补齐未绑定的订单号。
    print(创建文本格式器("[%(订单号)s] %(message)s", 默认字段={"订单号": "无"}).format(记录))

    # 示例5：错误的格式占位符会在创建时报告。
    try:
        创建文本格式器("{message}")
    except ValueError as 错误:
        print(错误)

    # 示例6：控制台按小时和分钟展示操作员与本次任务。
    输出 = logging.StreamHandler()
    输出.setFormatter(创建文本格式器("%(asctime)s %(操作员)s %(message)s", 时间格式="%H:%M"))
    服务 = logging.Logger("出库")
    服务.addHandler(输出)
    服务.info("发货 %s 件", 8, extra={"操作员": "小王"})
