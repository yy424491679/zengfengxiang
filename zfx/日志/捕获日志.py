import logging
from collections import deque
from contextlib import AbstractContextManager, contextmanager
from typing import Iterator


def 捕获日志(
    记录器: logging.Logger, *, 最多条数: int = 100, 级别: str | int = logging.NOTSET,
    格式器: logging.Formatter | None = None,
) -> AbstractContextManager[deque[str]]:
    """在 with 块里临时旁听一个记录器，把最近的日志文字放入队列，适合测试或查看任务执行摘要。

    功能说明:
        退出时自动移除临时输出，原有输出继续工作。只收集已经通过记录器级别及过滤器的消息。
        超过最多条数后会自动丢弃最老的消息。队列包含这段时间内所有线程到达此记录器的消息。
        级别可传“警告”、WARNING 或 logging.WARNING 等整数常量。并发任务建议在退出后再遍历结果。

    Args:
        记录器 (logging.Logger): 接收本次操作的日志记录器。
        最多条数 (int): 内存中保留的最新日志条数，超限时移除最早的一条。
        级别 (str | int): 日志严重程度，例如“信息”、WARNING 或对应的整数。
        格式器 (logging.Formatter | None): 负责把每条日志转成文字的标准 logging 格式器；None 采用该输出的默认格式。

    Returns:
        AbstractContextManager[deque[str]]: with 块中得到保存最近日志文字的双端队列，退出后仍可读取。

    Raises:
        TypeError: 进入 with 时记录器、格式器或级别的类型不正确。
        ValueError: 进入 with 时条数不是正整数，或级别名称未注册。
    """
    @contextmanager
    def 运行() -> Iterator[deque[str]]:
        if not isinstance(记录器, logging.Logger):
            raise TypeError("记录器必须是 logging.Logger 对象")
        if isinstance(最多条数, bool) or not isinstance(最多条数, int) or 最多条数 <= 0:
            raise ValueError("最多条数必须是正整数")
        if isinstance(级别, str):
            名称 = {"调试": "DEBUG", "信息": "INFO", "警告": "WARNING", "错误": "ERROR", "严重": "CRITICAL"}
            数值 = logging.getLevelName(名称.get(级别, 级别.upper()))
            if not isinstance(数值, int):
                raise ValueError(f"无法识别的日志级别：{级别}")
        elif isinstance(级别, int) and not isinstance(级别, bool):
            数值 = 级别
        else:
            raise TypeError("级别必须是字符串或整数")
        if 格式器 is not None and not isinstance(格式器, logging.Formatter):
            raise TypeError("格式器必须是 logging.Formatter 或 None")
        结果: deque[str] = deque(maxlen=最多条数)

        class 捕获输出(logging.Handler):
            def emit(self, record: logging.LogRecord) -> None:
                结果.append(self.format(record))

        输出 = 捕获输出(数值)
        输出.setFormatter(格式器)
        记录器.addHandler(输出)
        try:
            yield 结果
        finally:
            记录器.removeHandler(输出)
            输出.close()

    return 运行()


if __name__ == "__main__":
    服务 = logging.Logger("示例", logging.INFO)

    # 示例1：读取块内产生的一条日志
    with 捕获日志(服务) as 消息:
        服务.info("准备完成")
    print(list(消息))

    # 示例2：没有产生日志时得到空队列
    with 捕获日志(服务) as 空结果:
        pass
    print(list(空结果))

    # 示例3：只保留最后两条
    with 捕获日志(服务, 最多条数=2) as 最近:
        for 次数 in range(3):
            服务.info("尝试 %d", 次数)
    print(list(最近))

    # 示例4：只看警告及以上
    with 捕获日志(服务, 级别=logging.WARNING) as 告警:
        服务.info("心跳")
        服务.warning("磁盘空间低")
    print(list(告警))

    # 示例5：容量为零时给出提示
    try:
        with 捕获日志(服务, 最多条数=0):
            pass
    except ValueError as 错误:
        print(错误)

    # 示例6：测试一批导入任务，留下级别和有问题的编号
    格式 = logging.Formatter("%(levelname)s %(message)s")
    with 捕获日志(服务, 格式器=格式, 级别=logging.WARNING) as 报告:
        for 编号, 数量 in [("A", 2), ("B", -1), ("C", 0)]:
            if 数量 < 0:
                服务.error("%s 的数量不能为负", 编号)
    assert list(报告) == ["ERROR B 的数量不能为负"]
