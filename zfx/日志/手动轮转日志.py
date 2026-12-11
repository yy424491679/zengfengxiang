import logging
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler


def 手动轮转日志(处理器: logging.Handler) -> None:
    """让一个按大小或时间轮转的文件输出现在就结束当前卷，适合在批处理结束或交接班时分卷。

    功能说明:
        传入添加文件输出返回的轮转处理器。返回后仍使用相同的记录器写下一卷。
        大小轮转需要至少保留一份历史。按时间轮转沿用标准库的时间后缀，同一周期内不能保证每次生成独立文件。
        轮转使用处理器的线程锁。多进程请在集中写入文件的监听进程里操作。

    Args:
        处理器 (logging.Handler): 由大小或时间轮转产生归档文件的文件处理器。

    Returns:
        None: 切换后由原处理器继续向活动文件写入。

    Raises:
        TypeError: 处理器不是按大小或按时间轮转的文件处理器。
        ValueError: 大小轮转处理器未配置历史卷。
        OSError: 无法关闭、重命名、创建或重新打开日志文件。
    """
    if not isinstance(处理器, (RotatingFileHandler, TimedRotatingFileHandler)):
        raise TypeError("请传入按大小或时间轮转的文件处理器")
    if isinstance(处理器, RotatingFileHandler) and 处理器.backupCount < 1:
        raise ValueError("大小轮转至少需要保留一份历史文件")
    处理器.acquire()
    try:
        处理器.doRollover()
    finally:
        处理器.release()


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 目录:
        路径 = Path(目录) / "服务.log"
        文件输出 = RotatingFileHandler(路径, maxBytes=4096, backupCount=2, encoding="utf-8")
        服务 = logging.Logger("服务")
        服务.addHandler(文件输出)
        try:
            # 示例1：提前将今天的内容保存到历史卷
            服务.info("第一班结束")
            手动轮转日志(文件输出)
            print((路径.parent / "服务.log.1").read_text(encoding="utf-8").strip())

            # 示例2：轮转后继续向原文件名写入
            服务.info("第二班开始")
            手动轮转日志(文件输出)
            print(路径.exists())

            # 示例3：历史文件数量遵循处理器的保留上限
            服务.info("第三班结束")
            手动轮转日志(文件输出)
            print(sorted(文件.name for 文件 in 路径.parent.glob("服务.log.*")))

            # 示例4：普通控制台输出不支持轮转
            try:
                手动轮转日志(logging.StreamHandler())
            except TypeError as 错误:
                print(错误)

            # 示例5：大小轮转保留零份时给出提示
            无历史 = RotatingFileHandler(Path(目录) / "临时.log", backupCount=0)
            try:
                手动轮转日志(无历史)
            except ValueError as 错误:
                print(错误)
            finally:
                无历史.close()

            # 示例6：每批任务作为一卷，按倒序归档最近两批结果
            for 批次 in ["日报", "周报"]:
                服务.info("%s 生成成功", 批次)
                手动轮转日志(文件输出)
            for 文件 in sorted(路径.parent.glob("服务.log.*")):
                print(文件.name, 文件.read_text(encoding="utf-8").strip())
        finally:
            服务.removeHandler(文件输出)
            文件输出.close()
