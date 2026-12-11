"""立即刷新记录器直接挂载的输出。"""

import logging
import threading


def 刷新日志(记录器: logging.Logger) -> int:
    """让记录器当前的各个输出立即刷新自己的缓冲区，并返回已刷新输出的数量。

    功能说明:
        包含调用者自行挂载的输出；空记录器返回 0。只刷新当前记录器，父记录器不受影响。
        某个处理器刷新失败时，异常直接传给调用者。普通文件输出会将 Python 缓冲区交给系统；系统断电持久性仍取决于存储设备。
        队列中的记录应先让监听端处理完毕，再刷新最终文件输出。

    Args:
        记录器 (logging.Logger): 接收本次操作的日志记录器。

    Returns:
        int: 已逐个刷新的输出端数量。

    Raises:
        ValueError: 传入了根记录器或非日志记录器对象。
    """
    if not isinstance(记录器, logging.Logger) or 记录器 is logging.getLogger():
        raise ValueError("请传入具名的 logging.Logger")
    with vars(记录器).setdefault("_zfx_config_lock", threading.RLock()):
        输出列表 = tuple(记录器.handlers)
        for 输出 in 输出列表:
            输出.acquire()
            try:
                输出.flush()
            finally:
                输出.release()
        return len(输出列表)


if __name__ == "__main__":
    import io
    from logging.handlers import MemoryHandler

    工作 = logging.Logger("后台任务", logging.INFO)
    # 示例1：没有输出时可安全调用。
    print(刷新日志(工作))
    # 示例2：刷新单个控制台输出。
    工作.addHandler(logging.StreamHandler())
    print(刷新日志(工作))
    # 示例3：刷新输出后可继续写。
    工作.info("第一阶段完成")
    刷新日志(工作)
    工作.info("开始第二阶段")
    # 示例4：对子记录器操作不会刷新父级输出。
    子任务 = logging.Logger("后台任务.子任务")
    子任务.parent = 工作
    print(刷新日志(子任务))
    # 示例5：拒绝把输出流误当记录器传入。
    try:
        刷新日志(io.StringIO())
    except ValueError as 异常:
        print(异常)
    # 示例6：把尚未达到容量阈值的一批内存日志送到目标流，生成阶段报告。
    报告 = io.StringIO()
    缓冲 = MemoryHandler(capacity=20, target=logging.StreamHandler(报告))
    工作.addHandler(缓冲)
    工作.info("已检查 12 个文件")
    print("刷新前", repr(报告.getvalue()))
    刷新日志(工作)
    print("刷新后", 报告.getvalue())
    工作.removeHandler(缓冲)
    缓冲.close()
