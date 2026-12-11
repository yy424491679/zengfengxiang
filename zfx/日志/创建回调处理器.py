import logging
from typing import Callable


def 创建回调处理器(
    回调: Callable[[str], object], *, 级别: str | int = "NOTSET", 格式器: logging.Formatter | None = None,
) -> logging.Handler:
    """将格式化后的每条日志文字传给一个函数。

    功能说明:
        可用于投递到界面队列、收集测试结果或接入现有通知程序。
        返回标准处理器，使用 记录器.addHandler(处理器) 挂载。回调在产生日志的线程运行，应尽快返回。
        回调内再次向同一处理器写日志会形成递归；更新界面时可由回调入队，再由界面线程取出。
        回调失败时交由标准日志错误处理机制报告。使用完后可从记录器移除并关闭处理器。

    Args:
        回调 (Callable[[str], object]): 接收一条已格式化字符串的函数，如队列的 put_nowait。
        级别 (str | int): 日志严重程度，例如“信息”、WARNING 或对应的整数。
        格式器 (logging.Formatter | None): 负责把每条日志转成文字的标准 logging 格式器；None 采用该输出的默认格式。

    Returns:
        logging.Handler: 挂到记录器后，会将格式化文字交给回调的处理器。

    Raises:
        TypeError: 回调不可调用，或格式器、级别的类型不正确。
        ValueError: 级别名称未注册。
    """
    if not callable(回调):
        raise TypeError("回调必须是可调用对象")
    if 格式器 is not None and not isinstance(格式器, logging.Formatter):
        raise TypeError("格式器必须是 logging.Formatter 或 None")
    if isinstance(级别, str):
        名称 = {"调试": "DEBUG", "信息": "INFO", "警告": "WARNING", "错误": "ERROR", "严重": "CRITICAL"}
        数值 = logging.getLevelName(名称.get(级别, 级别.upper()))
        if not isinstance(数值, int):
            raise ValueError(f"无法识别的日志级别：{级别}")
    elif isinstance(级别, int) and not isinstance(级别, bool):
        数值 = 级别
    else:
        raise TypeError("级别必须是字符串或整数")

    class 回调处理器(logging.Handler):
        def emit(self, record: logging.LogRecord) -> None:
            try:
                回调(self.format(record))
            except RecursionError:
                raise
            except Exception:
                self.handleError(record)

    输出 = 回调处理器(数值)
    输出.setFormatter(格式器)
    return 输出


if __name__ == "__main__":
    from queue import Queue

    # 示例1：在终端显示每条日志
    服务 = logging.Logger("服务")
    服务.addHandler(创建回调处理器(print))
    服务.info("已启动")

    # 示例2：把消息放入列表
    历史 = []
    保存 = 创建回调处理器(历史.append)
    保存.handle(logging.makeLogRecord({"msg": "一条记录"}))
    print(历史)

    # 示例3：只接收达到警告级别的消息
    告警 = logging.Logger("告警")
    告警.addHandler(创建回调处理器(print, 级别="警告"))
    告警.info("普通进度")
    告警.error("磁盘写入失败")

    # 示例4：指定给回调的文字格式
    格式 = logging.Formatter("%(levelname)s | %(message)s")
    格式化 = 创建回调处理器(print, 格式器=格式)
    格式化.handle(logging.makeLogRecord({"msg": "请核对连接", "levelname": "WARNING"}))

    # 示例5：回调必须是函数等可调用对象
    try:
        创建回调处理器("显示日志")
    except TypeError as 错误:
        print(错误)

    # 示例6：工作线程投递进度，界面线程可定时取出并更新文本框
    待展示 = Queue()
    界面输出 = 创建回调处理器(待展示.put_nowait)
    任务 = logging.Logger("清理")
    任务.addHandler(界面输出)
    任务.info("检查了 %d 个邮箱", 25)
    print("界面显示", 待展示.get_nowait())
    任务.removeHandler(界面输出)
    界面输出.close()
