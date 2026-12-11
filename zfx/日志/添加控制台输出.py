"""向日志记录器添加显示在控制台或其他文本流的输出。"""

import logging
import sys
import threading
from typing import TextIO


def 添加控制台输出(记录器: logging.Logger, *, 输出流: TextIO | None = None,
             级别: str | int = "NOTSET", 格式器: logging.Formatter | None = None) -> logging.StreamHandler:
    """把记录器的消息写到终端、内存文本流或自选的文本流，并返回输出对象。

    功能说明:
        默认发往标准错误流，级别跟随记录器。独立输出级别可继续筛选记录器已放行的消息。
        对同一记录器和同一流重复使用相同配置会返回原输出；配置冲突会抛出 ValueError。
        自定义格式器重复挂载时请传入同一实例。流由调用者管理，关闭输出不会关闭流。

    Args:
        记录器 (logging.Logger): 接收本次操作的日志记录器。
        输出流 (TextIO | None): 接收文字的可写流，省略时使用标准错误流。
        级别 (str | int): 日志严重程度，例如“信息”、WARNING 或对应的整数。
        格式器 (logging.Formatter | None): 负责把每条日志转成文字的标准 logging 格式器；None 采用该输出的默认格式。

    Returns:
        logging.StreamHandler: 新添加或按同一目标与配置复用的控制台输出端。

    Raises:
        ValueError: 记录器或级别无效，或同一文本流已绑定其他配置。
        TypeError: 输出流缺少 write 或 flush，或格式器不是 logging.Formatter。
    """
    if not isinstance(记录器, logging.Logger) or 记录器 is logging.getLogger():
        raise ValueError("请传入具名的 logging.Logger")
    if isinstance(级别, str):
        中文级别 = {"调试": "DEBUG", "信息": "INFO", "警告": "WARNING", "错误": "ERROR", "严重": "CRITICAL", "未设置": "NOTSET"}
        级别 = 中文级别.get(级别, 级别.upper())
        级别 = logging.getLevelName(级别)
    if type(级别) is not int or 级别 < 0:
        raise ValueError("级别应为 DEBUG、INFO、WARNING、ERROR、CRITICAL 等名称或非负整数")
    流 = sys.stderr if 输出流 is None else 输出流
    if not callable(getattr(流, "write", None)) or not callable(getattr(流, "flush", None)):
        raise TypeError("输出流应有 write 和 flush 方法")
    if 格式器 is not None and not isinstance(格式器, logging.Formatter):
        raise TypeError("格式器应为 logging.Formatter")
    设置 = (级别, 格式器)
    with vars(记录器).setdefault("_zfx_config_lock", threading.RLock()):
        for 现有 in 记录器.handlers:
            if isinstance(现有, logging.StreamHandler) and 现有.stream is 流:
                if getattr(现有, "_zfx_console_spec", None) != 设置:
                    raise ValueError("该文本流已绑定其他配置，请调整现有输出或使用不同文本流")
                return 现有
        输出 = logging.StreamHandler(流)
        输出.setLevel(级别)
        输出.setFormatter(格式器 if 格式器 is not None else logging.Formatter("%(asctime)s [%(levelname)s] %(name)s %(message)s"))
        输出._zfx_owned = True
        输出._zfx_console_spec = 设置
        记录器.addHandler(输出)
        return 输出


if __name__ == "__main__":
    from io import StringIO

    任务 = logging.Logger("下载", logging.DEBUG)
    # 示例1：默认把运行消息写到终端。
    终端 = 添加控制台输出(任务)
    任务.info("开始下载")
    # 示例2：同一流只挂载一次。
    print(终端 is 添加控制台输出(任务))
    # 示例3：将错误消息同时捕获到内存。
    错误 = StringIO()
    添加控制台输出(任务, 输出流=错误, 级别="错误")
    任务.warning("将重试")
    print(错误.getvalue() == "")
    # 示例4：单独为另一个输出设置格式。
    摘要 = StringIO()
    添加控制台输出(任务, 输出流=摘要, 格式器=logging.Formatter("%(message)s"))
    任务.info("第 1 页完成")
    print(摘要.getvalue())
    # 示例5：误将文件名当作输出流会报错。
    try:
        添加控制台输出(任务, 输出流="任务.log")
    except TypeError as 异常:
        print(异常)
    # 示例6：同时为终端、错误统计与交付报告保留不同粒度的信息。
    报告 = StringIO()
    添加控制台输出(任务, 输出流=报告, 级别="WARNING", 格式器=logging.Formatter("%(levelname)s %(message)s"))
    任务.error("第 2 页下载失败")
    print("错误明细", 错误.getvalue(), "交付摘要", 报告.getvalue())
