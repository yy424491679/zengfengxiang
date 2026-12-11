"""在单独的线程中把队列中的记录交给目标记录器。"""

import logging
import threading
from logging.handlers import QueueHandler
from queue import Full
from typing import Any


class _日志监听器:
    def __init__(self, 队列, 目标):
        self._队列 = 队列
        self._目标 = 目标
        self._首个错误 = None
        self._错误数 = 0
        self._停止锁 = threading.Lock()
        self._线程 = threading.Thread(target=self._运行, name="zfx日志监听", daemon=True)
        self._线程.start()

    def _登记错误(self, 错误):
        if self._首个错误 is None:
            self._首个错误 = 错误
        self._错误数 += 1

    def _运行(self):
        完成 = getattr(self._队列, "task_done", None)
        try:
            while True:
                记录 = self._队列.get()
                try:
                    if 记录 is None:
                        return
                    if self._目标.isEnabledFor(记录.levelno):
                        self._目标.handle(记录)
                except Exception as 错误:
                    self._登记错误(错误)
                finally:
                    if 完成 is not None:
                        完成()
        except Exception as 错误:
            self._登记错误(错误)

    def stop(self) -> None:
        """通知监听线程处理完已入队的日志，等待它退出。

        功能说明:
            调用前应让所有生产日志的线程和子进程结束。该方法会发送停止信号，
            等待监听线程处理在信号之前到达的记录，可在成功停止后再次调用。
            文件输出、队列由调用者关闭；标准处理器内部自行处理的错误遵循 logging 的错误策略。

        Returns:
            None: 监听线程已结束。

        Raises:
            RuntimeError: 在监听线程内调用，或监听线程曾遇到未被输出端处理的异常。
                后者包含错误次数，__cause__ 保留首个异常；再次调用仍会报告该错误。
        """
        if threading.current_thread() is self._线程:
            raise RuntimeError("请在监听线程以外调用 stop()")
        with self._停止锁:
            while self._线程.is_alive():
                try:
                    self._队列.put(None, block=True, timeout=0.1)
                except Full:
                    continue
                self._线程.join()
                break
            if self._首个错误 is not None:
                raise RuntimeError(f"日志监听出现 {self._错误数} 次异常") from self._首个错误

    def __enter__(self):
        return self

    def __exit__(self, 类型, 原异常, 堆栈):
        self.stop()


def 启动日志监听(队列: Any, 目标记录器: logging.Logger) -> _日志监听器:
    """启动一个后台线程，从队列取出日志并按目标记录器的级别、过滤器以及输出配置处理。

    功能说明:
        返回的监听器可用 with 管理，或在结束时调用 stop()。停止会等候先前的记录处理完毕。
        线程间可用 queue.Queue；进程间用 multiprocessing.Queue，且只在主进程启动一个监听器。
        队列专用于日志，None 是内部停止信号。先等所有写日志的线程或子进程结束，再停止监听，
        最后关闭文件输出和队列。目标输出不得把日志送回同一个队列。
        目标过滤器或输出端抛出异常时，监听线程继续处理其余记录；stop() 会用 RuntimeError 汇报次数并保留首个异常原因。标准处理器自行处理的错误遵循 logging 的错误策略。

    Args:
        队列 (queue.Queue | multiprocessing.Queue): 生产端和监听端共用的 queue.Queue 或 multiprocessing.Queue。
        目标记录器 (logging.Logger): 在监听线程里真正写入文件或其他输出的记录器。

    Returns:
        _日志监听器: 已启动的监听器，可用 with 管理，或在生产端结束后调用 stop() 排空队列。

    Raises:
        TypeError: 队列未提供 put 和 get 方法，或目标不是 logging.Logger。
        ValueError: 目标自身或其传播链上的队列输出会将记录送回同一个队列。
    """
    if not isinstance(目标记录器, logging.Logger):
        raise TypeError("目标记录器必须是 logging.Logger")
    if not callable(getattr(队列, "put", None)) or not callable(getattr(队列, "get", None)):
        raise TypeError("队列需要提供 put 和 get 方法")
    当前 = 目标记录器
    while 当前 is not None:
        if any(isinstance(输出, QueueHandler) and 输出.queue is 队列 for 输出 in 当前.handlers):
            raise ValueError("目标记录器不能把日志送回正在监听的队列")
        当前 = 当前.parent if 当前.propagate else None
    return _日志监听器(队列, 目标记录器)


if __name__ == "__main__":
    from io import StringIO
    from queue import Queue

    缓冲 = StringIO()
    接收 = logging.Logger("接收", logging.INFO)
    接收.addHandler(logging.StreamHandler(缓冲))
    信箱 = Queue()

    # 示例1：发送一条标准记录，退出 with 后已经写完
    with 启动日志监听(信箱, 接收):
        信箱.put(logging.LogRecord("来源", logging.INFO, "", 0, "你好", (), None))
    print(缓冲.getvalue().strip())

    # 示例2：队列可以为空，手动停止
    监听 = 启动日志监听(信箱, 接收)
    监听.stop()

    # 示例3：接收端的级别会过滤调试记录
    with 启动日志监听(信箱, 接收):
        信箱.put(logging.LogRecord("调试", logging.DEBUG, "", 0, "调试细节", (), None))
    print("调试细节" in 缓冲.getvalue())

    # 示例4：防止把消息循环送回原队列
    环形 = logging.Logger("错误目标")
    环形.addHandler(QueueHandler(信箱))
    try:
        启动日志监听(信箱, 环形)
    except ValueError as 错误:
        print(错误)

    # 示例5：重复停止同一个监听器
    可重复停止 = 启动日志监听(信箱, 接收)
    可重复停止.stop()
    可重复停止.stop()

    # 示例6：有容量限制的队列，把三条任务记录完整写入同一份输出
    小信箱 = Queue(maxsize=1)
    with 启动日志监听(小信箱, 接收):
        for 编号 in range(3):
            小信箱.put(logging.LogRecord("任务", logging.INFO, "", 0, "任务 %d 完成", (编号,), None))
    print(缓冲.getvalue().strip())
