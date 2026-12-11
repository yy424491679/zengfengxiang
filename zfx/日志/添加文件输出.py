"""向日志记录器添加普通文件、大小轮转文件或时间轮转文件。"""

import codecs
import logging
import threading
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler
from pathlib import Path


def 添加文件输出(记录器: logging.Logger, 文件路径: str | Path, *, 级别: str | int = "NOTSET",
           格式器: logging.Formatter | None = None, 每卷字节数: int = 0, 轮转周期: str | None = None,
           周期间隔: int = 1, 保留份数: int = 5, UTC: bool = False,
           编码: str = "utf-8") -> logging.FileHandler:
    """将日志追加到文件，可按大小或时间切换到新文件，并限制旧文件数量。

    功能说明:
        每卷字节数设为正数可按大小轮转。时间周期可填 秒、分、时、天、午夜、
        周一至周日，或标准库的 S、M、H、D、MIDNIGHT、W0 至 W6。到期后在下一条
        日志到来时轮转。UTC=True 让时间轮转使用 UTC，默认使用本地时间。
        保留份数是允许保留的旧文件数，开启轮转时至少为 1。一次只能选一种轮转方式。
        大小是近似阈值，多字节字符和单条很长的日志可能使文件超过阈值，单条消息不会拆分。
        父目录自动创建。相同记录器、路径与配置返回原输出，不同配置抛出 ValueError。
        文件只应由一个输出负责写入，跨进程请用队列交给单个监听端落盘。

    Args:
        记录器 (logging.Logger): 接收本次操作的日志记录器。
        文件路径 (str | Path): 输出日志的目标文件名，可包含尚未创建的父目录。
        级别 (str | int): 日志严重程度，例如“信息”、WARNING 或对应的整数。
        格式器 (logging.Formatter | None): 负责把每条日志转成文字的标准 logging 格式器；None 采用该输出的默认格式。
        每卷字节数 (int): 按大小分卷的近似字节阈值；0 关闭大小轮转。
        轮转周期 (str | None): 按时间切换文件的周期，例如“午夜”或“周一”；None 不启用时间轮转。
        周期间隔 (int): 多少个指定周期轮转一次，默认为每个周期。
        保留份数 (int): 最多保留的旧卷数量，不含当前正在写入的文件。
        UTC (bool): 时间轮转是否以 UTC 计算，默认使用本机时间。
        编码 (str): 追加写入日志时使用的字符编码，默认 UTF-8。

    Returns:
        logging.FileHandler: 新添加或复用的文件输出端；配置分卷后为相应的轮转处理器。

    Raises:
        ValueError: 记录器、级别、路径或轮转选项无效，或该路径已绑定冲突的配置。
        TypeError: UTC 开关、周期名称或格式器的类型不正确。
        LookupError: Python 无法识别指定的字符编码。
        OSError: 无法创建父目录或打开目标文件。
    """
    if not isinstance(记录器, logging.Logger) or 记录器 is logging.getLogger():
        raise ValueError("请传入具名的 logging.Logger")
    if isinstance(级别, str):
        中文级别 = {"调试": "DEBUG", "信息": "INFO", "警告": "WARNING", "错误": "ERROR", "严重": "CRITICAL", "未设置": "NOTSET"}
        级别 = 中文级别.get(级别, 级别.upper())
        级别 = logging.getLevelName(级别)
    if type(级别) is not int or 级别 < 0:
        raise ValueError("级别应为 DEBUG、INFO、WARNING、ERROR、CRITICAL 等名称或非负整数")
    if type(每卷字节数) is not int or 每卷字节数 < 0:
        raise ValueError("每卷字节数应为非负整数，0 表示不用大小轮转")
    if type(保留份数) is not int or 保留份数 < 0:
        raise ValueError("保留份数应为非负整数")
    if type(周期间隔) is not int or 周期间隔 < 1:
        raise ValueError("周期间隔应为正整数")
    if type(UTC) is not bool:
        raise TypeError("UTC 应为 True 或 False")
    if 轮转周期 is not None:
        if not isinstance(轮转周期, str):
            raise TypeError("轮转周期应为字符串")
        周期名 = {"秒": "S", "分": "M", "时": "H", "天": "D", "午夜": "MIDNIGHT",
               "周一": "W0", "周二": "W1", "周三": "W2", "周四": "W3",
               "周五": "W4", "周六": "W5", "周日": "W6"}
        轮转周期 = 周期名.get(轮转周期, 轮转周期.upper())
        if 轮转周期 not in 周期名.values():
            raise ValueError("未知轮转周期，请填写 秒、分、时、天、午夜 或 周一至周日")
    elif UTC or 周期间隔 != 1:
        raise ValueError("UTC 和周期间隔仅在指定轮转周期时生效")
    if 每卷字节数 and 轮转周期:
        raise ValueError("按大小轮转和按时间轮转只能选一种")
    if (每卷字节数 or 轮转周期) and not 保留份数:
        raise ValueError("开启轮转时请至少保留一份旧文件")
    if 格式器 is not None and not isinstance(格式器, logging.Formatter):
        raise TypeError("格式器应为 logging.Formatter")
    if not 文件路径:
        raise ValueError("文件路径不能为空")
    编码 = codecs.lookup(编码).name
    文件设置 = (级别, 格式器, 每卷字节数, 轮转周期, 周期间隔,
            保留份数 if 每卷字节数 or 轮转周期 else 0, UTC, 编码)
    with vars(记录器).setdefault("_zfx_config_lock", threading.RLock()):
        路径 = Path(文件路径).resolve()
        for 现有 in 记录器.handlers:
            if isinstance(现有, logging.FileHandler) and Path(现有.baseFilename).resolve() == 路径:
                if getattr(现有, "_zfx_file_spec", None) != 文件设置:
                    raise ValueError(f"文件已有不同配置的输出，请使用另一个路径或先关闭当前输出：{路径}")
                return 现有
        路径.parent.mkdir(parents=True, exist_ok=True)
        if 轮转周期:
            输出 = TimedRotatingFileHandler(路径, when=轮转周期, interval=周期间隔,
                                           backupCount=保留份数, utc=UTC, encoding=编码)
        elif 每卷字节数:
            输出 = RotatingFileHandler(路径, maxBytes=每卷字节数, backupCount=保留份数, encoding=编码)
        else:
            输出 = logging.FileHandler(路径, encoding=编码)
        输出.setFormatter(格式器 if 格式器 is not None else logging.Formatter("%(asctime)s [%(levelname)s] %(name)s %(message)s"))
        输出.setLevel(级别)
        输出._zfx_owned = True
        输出._zfx_file_spec = 文件设置
        记录器.addHandler(输出)
        return 输出


if __name__ == "__main__":
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 目录:
        根 = Path(目录)
        作业 = logging.Logger("清理任务", logging.DEBUG)
        try:
            # 示例1：追加到 UTF-8 文件。
            常规 = 添加文件输出(作业, 根 / "运行.log")
            作业.info("任务开始")
            # 示例2：重复挂载会复用原输出。
            print(常规 is 添加文件输出(作业, 根 / "运行.log"))
            # 示例3：只将错误另存到单独文件，每满指定大小便轮转。
            添加文件输出(作业, 根 / "错误.log", 级别="错误", 每卷字节数=500, 保留份数=2)
            # 示例4：每天午夜按本地时间分卷，保留一周。
            添加文件输出(作业, 根 / "每日.log", 轮转周期="午夜", 保留份数=7)
            # 示例5：配置互相冲突时，捕获参数错误。
            try:
                添加文件输出(作业, 根 / "错误配置.log", 每卷字节数=1024, 轮转周期="天")
            except ValueError as 异常:
                print(异常)
            # 示例6：从任务全量日志中分出按 UTC 每周轮转的警告摘要。
            摘要 = 根 / "周报" / "告警.log"
            添加文件输出(作业, 摘要, 级别="警告", 轮转周期="周一", UTC=True,
                   格式器=logging.Formatter("%(levelname)s %(message)s"))
            作业.info("已扫描 500 个账号")
            作业.warning("有 2 个账号需要复核")
            print(摘要.read_text(encoding="utf-8"))
        finally:
            for 输出 in 作业.handlers[:]:
                作业.removeHandler(输出)
                输出.close()
