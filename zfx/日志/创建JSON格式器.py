"""将日志记录整理成可以逐行处理的 JSON。"""

import json
import logging
import math
from datetime import datetime, timezone


def 创建JSON格式器(
    *, 使用UTC: bool = True, 包含位置: bool = False, 包含运行信息: bool = False
) -> logging.Formatter:
    """把每条日志写成一行 JSON，同时保留异常信息和 extra 中的自定义字段。

    功能说明:
        时间为带时区的 ISO 8601 字符串。包含位置时记录文件、行号、函数，包含运行信息时
        记录进程号和线程名。附加属性位于“字段”对象，堆栈位于“异常”或“堆栈”字段。普通 JSON 类型保留类型，路径等其他对象转为字符串。
        循环引用、过深的数据用文字占位。消息和异常里的换行在 JSON 内自动转义。

    Args:
        使用UTC (bool): True 使用 UTC 时间，False 使用本机时区。
        包含位置 (bool): 是否记录产生消息的文件、函数和行号。
        包含运行信息 (bool): 是否在输出中附带线程名和进程号。

    Returns:
        logging.Formatter: 将一条记录格式化成单行 JSON 的格式器。
    """
    标准字段 = set(logging.LogRecord("", 0, "", 0, "", (), None).__dict__)
    标准字段.update(("message", "asctime"))

    def 规范值(值, 路径):
        if 值 is None or isinstance(值, (str, bool, int)):
            return 值
        if isinstance(值, float):
            return 值 if math.isfinite(值) else str(值)
        if isinstance(值, (dict, list, tuple)):
            if id(值) in 路径:
                return "[循环引用]"
            if len(路径) >= 64:
                return "[嵌套过深]"
            下层 = 路径 | {id(值)}
            if isinstance(值, dict):
                return {str(键): 规范值(内容, 下层) for 键, 内容 in 值.items()}
            return [规范值(元素, 下层) for 元素 in 值]
        return str(值)

    class 单行格式器(logging.Formatter):
        def format(self, record: logging.LogRecord) -> str:
            时刻 = datetime.fromtimestamp(record.created, timezone.utc)
            if not 使用UTC:
                时刻 = 时刻.astimezone()
            行 = {
                "时间": 时刻.isoformat(timespec="milliseconds"),
                "级别": record.levelname,
                "记录器": record.name,
                "消息": record.getMessage(),
            }
            if 包含位置:
                行["位置"] = {"文件": record.pathname, "行号": record.lineno, "函数": record.funcName}
            if 包含运行信息:
                行["进程号"] = record.process
                行["线程名"] = record.threadName
            字段 = {键: 值 for 键, 值 in vars(record).items() if 键 not in 标准字段}
            if 字段:
                行["字段"] = 规范值(字段, set())
            if record.exc_info:
                行["异常"] = self.formatException(record.exc_info)
            elif record.exc_text:
                行["异常"] = record.exc_text
            if record.stack_info:
                行["堆栈"] = record.stack_info
            文本 = json.dumps(行, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
            # 某些操作系统路径含孤立代理字符；将其转为 JSON 转义，仍可写入 UTF-8。
            return 文本.encode("utf-8", "backslashreplace").decode("utf-8")

    return 单行格式器()


if __name__ == "__main__":
    import sys
    from pathlib import Path

    记录 = logging.makeLogRecord({"name": "采集任务", "msg": "处理完成", "levelname": "INFO"})

    # 示例1：一条记录就是一行有效的 JSON。
    print(创建JSON格式器().format(记录))

    # 示例2：采用本机时区，时间字段含时区偏移。
    print(json.loads(创建JSON格式器(使用UTC=False).format(记录))["时间"])

    # 示例3：定位日志来自哪个文件。
    print(json.loads(创建JSON格式器(包含位置=True).format(记录))["位置"])

    # 示例4：把运行信息交给排查并发问题的人。
    print(创建JSON格式器(包含运行信息=True).format(记录))

    # 示例5：异常堆栈里的换行不会拆出第二条日志。
    try:
        int("无效")
    except ValueError:
        出错记录 = logging.makeLogRecord({"msg": "解析失败", "exc_info": sys.exc_info()})
        print(创建JSON格式器().format(出错记录))

    # 示例6：记录订单的批次、数量和导出路径，供下游按字段检索。
    输出 = logging.StreamHandler()
    输出.setFormatter(创建JSON格式器(包含位置=True, 包含运行信息=True))
    业务 = logging.Logger("导出")
    业务.addHandler(输出)
    业务.info("完成 %d 项", 3, extra={"批次": "A02", "数量": 3, "路径": Path("订单.csv")})
