"""让线程或子进程把日志交给同一个写入端。"""

import copy
import logging
import math
from logging.handlers import QueueHandler
from typing import Any


class _队列输出(QueueHandler):
    def __init__(self, 队列, 超时):
        super().__init__(队列)
        self._超时 = 超时
        self._zfx_owned = True

    def prepare(self, record):
        # traceback 对象不可跨进程序列化，单独保留其文字供接收端排版。
        副本 = copy.copy(record)
        副本.msg = record.getMessage()
        副本.args = None
        if 副本.exc_info:
            副本.exc_text = logging.Formatter().formatException(副本.exc_info)
        副本.exc_info = None
        return 副本

    def emit(self, record):
        # 标准 QueueHandler 会吞下队列满的异常；这里让生产者能决定如何处理。
        self.queue.put(self.prepare(record), block=True, timeout=self._超时)


def 创建队列记录器(名称: str, 队列: Any, *, 级别: str | int = "INFO",
             入队超时: float | None = 5.0) -> logging.Logger:
    """创建一个只向指定队列写入的记录器，让多个线程或进程把日志交给同一个监听端写文件。

    功能说明:
        名称用来标记来源。每次调用返回独立的 logging.Logger，不会修改同名的全局记录器。
        队列可用 queue.Queue 或 multiprocessing.Queue。子进程应接收队列，并在进程内创建记录器。
        消息、异常堆栈会在入队前转成文字；通过 extra 传给多进程的字段值须能被 pickle 序列化。
        返回记录器后，调用 info、error 等方法入队；在时限内无空位会在写入处抛出 queue.Full。
        日志级别可用“信息”、"INFO" 等名称或非负整数。结束时先停止生产日志，再排空监听端。

    Args:
        名称 (str): 记录器的名称，用来区分不同模块或任务来源。
        队列 (queue.Queue | multiprocessing.Queue): 连接生产端与监听端的同一个队列，多进程时用 multiprocessing.Queue。
        级别 (str | int): 日志严重程度，例如“信息”、WARNING 或对应的整数。
        入队超时 (float | None): 等待空位的秒数，默认 5 秒。0 在队列满时立即抛出 queue.Full，None 一直等待。

    Returns:
        logging.Logger: 向指定队列投递记录的独立记录器。

    Raises:
        ValueError: 名称为空，或级别、入队超时无效。
        TypeError: 队列未提供 put 和 get 方法。
    """
    if not isinstance(名称, str) or not 名称.strip():
        raise ValueError("名称必须是非空字符串")
    if not callable(getattr(队列, "put", None)) or not callable(getattr(队列, "get", None)):
        raise TypeError("队列需要提供 put 和 get 方法")
    if 入队超时 is not None and (isinstance(入队超时, bool) or not isinstance(入队超时, (int, float))
                          or not math.isfinite(入队超时) or 入队超时 < 0):
        raise ValueError("入队超时必须是非负有限秒数或 None")
    if isinstance(级别, str):
        别名 = {"调试": "DEBUG", "信息": "INFO", "警告": "WARNING", "错误": "ERROR", "严重": "CRITICAL", "未设置": "NOTSET"}
        级别 = 别名.get(级别, 级别.upper())
    elif isinstance(级别, bool) or not isinstance(级别, int) or 级别 < 0:
        raise ValueError("级别必须是已注册的名称或非负整数")
    # 单独的名称空间让 setLevel 正确刷新级别缓存，又不会改动同名的全局记录器。
    管理器 = logging.Manager(logging.RootLogger(logging.NOTSET))
    记录器 = 管理器.getLogger(名称)
    记录器.setLevel(级别)
    记录器.propagate = False
    记录器.addHandler(_队列输出(队列, 入队超时))
    return 记录器


if __name__ == "__main__":
    from queue import Full, Queue

    # 示例1：查看送入队列的一条消息
    队列 = Queue()
    创建队列记录器("收件", 队列).info("开始")
    print(队列.get_nowait().getMessage())

    # 示例2：级别不足时不会入队
    创建队列记录器("提醒", 队列, 级别="警告").info("常规状态")
    print(队列.empty())

    # 示例3：使用标准格式化参数
    创建队列记录器("计数", 队列).info("本次 %d 封", 3)
    print(队列.get_nowait().msg)

    # 示例4：名称不能为空
    try:
        创建队列记录器("", 队列)
    except ValueError as 错误:
        print(错误)

    # 示例5：队列满时立即报告，交给调用者处理
    小队列 = Queue(maxsize=1)
    发送 = 创建队列记录器("快速入队", 小队列, 入队超时=0)
    发送.info("第一条")
    try:
        发送.info("第二条")
    except Full:
        print("队列已满")

    # 示例6：把多个任务的结果和任务编号放在同一队列
    工作日志 = 创建队列记录器("导入", 队列)
    for 编号 in (101, 102, 103):
        工作日志.info("导入成功", extra={"任务号": 编号})
    for _ in range(3):
        结果 = 队列.get_nowait()
        print(结果.任务号, 结果.getMessage())
