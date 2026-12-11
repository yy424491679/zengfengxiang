"""释放一个记录器上由本分类创建的输出。"""

import logging
import threading


def 关闭日志(记录器: logging.Logger) -> int:
    """刷新并移除该记录器由 zfx 添加的输出，释放文件句柄并返回关闭的数量。

    功能说明:
        手动 addHandler 挂载的回调、缓冲等处理器由调用者自行关闭。重复调用返回 0。关闭后可用同名
        重新创建记录器。应先结束写日志的线程；队列使用者应先停止监听并排空队列。
        如果某个输出刷新或关闭失败，会继续尝试其他输出并在最后抛出第一个异常。

    Args:
        记录器 (logging.Logger): 接收本次操作的日志记录器。

    Returns:
        int: 此次关闭的自有输出端数量；没有待关闭的输出时为 0。

    Raises:
        ValueError: 传入了根记录器或非日志记录器对象。
    """
    if not isinstance(记录器, logging.Logger) or 记录器 is logging.getLogger():
        raise ValueError("请传入具名的 logging.Logger")
    with vars(记录器).setdefault("_zfx_config_lock", threading.RLock()):
        待关闭 = [输出 for 输出 in 记录器.handlers if getattr(输出, "_zfx_owned", False)]
        首个错误 = None
        for 输出 in 待关闭:
            记录器.removeHandler(输出)
            try:
                try:
                    输出.flush()
                finally:
                    输出.close()
            except Exception as 异常:
                if 首个错误 is None:
                    首个错误 = 异常
        vars(记录器).pop("_zfx_initial_spec", None)
        if 首个错误 is not None:
            raise 首个错误
        return len(待关闭)


if __name__ == "__main__":
    from io import StringIO
    from pathlib import Path
    from tempfile import TemporaryDirectory

    # 示例1：关闭空记录器。
    任务 = logging.Logger("作业")
    print(关闭日志(任务))
    # 示例2：重复结束也是安全的。
    print(关闭日志(任务))
    # 示例3：其他代码拥有的终端输出会保留。
    终端 = logging.StreamHandler()
    任务.addHandler(终端)
    关闭日志(任务)
    print(终端 in 任务.handlers)
    # 示例4：根记录器不应由单个任务关闭。
    try:
        关闭日志(logging.getLogger())
    except ValueError as 异常:
        print(异常)
    # 示例5：写入内存的外部输出仍可继续记录。
    文本流 = StringIO()
    任务.addHandler(logging.StreamHandler(文本流))
    关闭日志(任务)
    任务.warning("未完成的任务")
    print(文本流.getvalue())
    # 示例6：由 zfx 创建记录器时，先结束输出，再移动本次日志归档。
    # 内嵌示例使用标准库模拟 zfx 挂载的文件输出，方便单独复制本文件运行。
    with TemporaryDirectory() as 目录:
        路径 = Path(目录) / "本轮.log"
        文件输出 = logging.FileHandler(路径, encoding="utf-8")
        文件输出._zfx_owned = True
        任务.addHandler(文件输出)
        任务.warning("第 1 轮结束")
        print("释放输出数", 关闭日志(任务))
        归档 = 路径.rename(路径.with_name("已完成.log"))
        print(归档.read_text(encoding="utf-8"))
